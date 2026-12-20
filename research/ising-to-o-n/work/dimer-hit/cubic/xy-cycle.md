# 十二点圆自旋环否定有符号方向的矩阵比较

## 反例

取 $N=2$，在十二点环 $\mathbb Z/12\mathbb Z$ 上用单位圆自旋和零场铁磁测度。每条边的强度均为 $7$，即联合密度与
$\exp(7\sum_{i=0}^{11}\cos(\theta_i-\theta_{i+1}))$ 成正比，$\theta_{12}=\theta_0$。取已有真键 $p=0,q=1$。置
$$
 s_v=\sum_i v_i s_i,\qquad C_{ij}=s_i\cdot s_j,\qquad
 v=(-9,-9,4,4,2,0,0,0,0,2,4,4).
$$
则
$$
 \boxed{\quad
 -0.004794<
 2\langle s_v\cdot s_0\rangle\langle s_v\cdot s_1\rangle
             -2\operatorname{Cov}(|s_v|^2,C_{01})
 <-0.004793 .
 \quad}                                                              \tag{1}
$$
因此[逆二点函数的导数矩阵](../direct.md#结论)在这张图上不半正定。由该文 (3)，(1) 的中项是
$N^2 v^\mathsf T K Y^{01}K v$。它也等于[割点增广比较](../glue.md)中的 $g_{01}v^\mathsf T T_{01} v$，故未增广的主块已经失败。这里的 $v$ 有正有负，(1) 没有否定非负窗口的径向比较，也没有否定对两个点积本身的比较。

## Fourier 展开

定义
$$
   b_m=\sum_{l=0}^\infty \frac{(7/2)^{2l+m}}{l!(l+m)!},
   \qquad
   P(w)=\sum_{k\in\mathbb Z}\prod_{t=0}^{11} b_{|k+w_t|},
                         \quad w\in\mathbb Z^{12},\quad Z=P(0).
$$
对 $e^{7\cos\theta}$ 分别展开 $e^{7 e^{\pm\mathrm i\theta}/2}$，得到其第 $k$ 个 Fourier 系数为 $b_{|k|}$。因此
$$
       Z\left\langle e^{\mathrm i\sum_t w_t(\theta_t-\theta_{t+1})}
                \right\rangle=P(w).
$$
事实上对每个角积分后，各条边在计入 $w$ 后的频率必须相同。以上级数绝对收敛，且 $P(-w)=P(w)$。

记 $w^{ij}_t=\mathbf1_{\{\min(i,j)\le t<\max(i,j)\}}$，$e_0$ 为第零条边的指标向量。定义 $p_d=P(w^{0d})$，$0\le d\le11$。则
$$
  Z\langle C_{ij}\rangle=p_{|i-j|},\qquad
  2 Z \langle C_{ij}C_{01}\rangle
                =P(w^{ij}+e_0)+P(w^{ij}-e_0)=:f_{ij}.
$$
令
$$
     a=\sum_i v_i p_i,\quad d=\sum_i v_i p_{|i-1|},\quad
     G=\sum_{ij}v_i v_j p_{|i-j|},\qquad F=\sum_{ij}v_i v_j f_{ij}.
$$
(1) 中项恰为
$$
                         \frac{2ad+2G p_1-ZF}{Z^2}.                 \tag{2}
$$

## 整数证书

把 $k$ 截至 $|k|\le32$，每个 $b_m$ 截至 $l\le56$，用波浪号记这些有限和。因为 $|w_t|\le2$，只用 $m\le34$。截去的每一份 $b_m$ 尾和至多
$$
                  2(7/2)^{114}/(57!)^2<10^{-90}.
$$
这是用从首个遗漏项起的相邻比小于 $1/2$ 得到的。每个 $b_m\le e^7<10^4$，有限的 $65$ 个乘积中逐因子相减，误差至多 $65\cdot12\cdot10^{44}\cdot10^{-90}$。遗漏的 $|k|\ge33$ 中，$m\ge |k|-2\ge31$，有
$$
     b_m\le \frac{(7/2)^m}{m!}\exp\left(\frac{49}{4(m+1)}\right)
           \le2\frac{(7/2)^m}{m!}.
$$
末项从 $m=31$ 起小于 $10^{-16}$，相邻比小于 $1/8$。所以全部遗漏乘积之和小于 $10^{-190}$。综上，(2) 所用每一份 $P$ 的总误差小于 $10^{-42}$。

以下代码只用整数。取 $D=2^{146}56!90!$，代码中的单系数是 $D\widetilde b_m$，各十二重乘积的和均带 $D^{12}$。可直接核对输出。

```python
from math import factorial as fac, prod

n, J, L, M = 12, 7, 56, 32
v = [-9,-9,4,4,2,0,0,0,0,2,4,4]
D = 2**146*fac(56)*fac(90)
def bessel(m):
    return sum(J**(2*j+m)*(D//(2**(2*j+m)*fac(j)*fac(j+m)))
               for j in range(L+1))
b = [bessel(i) for i in range(M+3)]
def moment(word):
    return sum(prod(b[abs(k+t)] for t in word) for k in range(-M,M+1))
z = moment([0]*n)
p = [moment([1]*d+[0]*(n-d)) for d in range(n)]
def mixed(i,j):
    if i>j:
        return mixed(j,i)
    w = [int(i<=t<j) for t in range(n)]
    return sum(moment([w[0]+e]+w[1:]) for e in (-1,1))
a = sum(x*p[i] for i,x in enumerate(v))
d = sum(x*p[abs(i-1)] for i,x in enumerate(v))
g = sum(x*y*p[abs(i-j)] for i,x in enumerate(v)
                          for j,y in enumerate(v))
f = sum(x*y*mixed(i,j) for i,x in enumerate(v)
                        for j,y in enumerate(v))
c = 2*a*d+2*g*p[1]-z*f
print(z//D**n)
print([x*10**8//z for x in [p[1],a,d,g,f]])
print(c*10**8//z**2)
```

```
970812315927035361781565766
[93202526, 5437466, 5437466, 3666892666, 6836343885]
-479377
```

第三行是 $10^8$ 乘 (2) 的截断值后向下取整。因此截断值在
$[-0.00479377,-0.00479376)$ 中。为确认除法的误差，$Z,\widetilde Z\ge1$，又 $|P(w)|\le Z$ 是特征函数的界。所以每一项 $P(w)/Z$ 与对应的截断比之差小于 $2\cdot10^{-42}$。用 $\sum_i |v_i|=38$ 在 (2) 的归一化各项上求和，误差小于 $10^{-36}$。这证明 (1)。
