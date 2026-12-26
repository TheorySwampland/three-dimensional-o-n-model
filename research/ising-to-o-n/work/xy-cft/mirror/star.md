# 四个圆方向的均衡与局部角势

**研究推导，待复核。** 本页证明[转移平方差](jacobi.md)右侧角势的严格型估计。主要一步是把任意方向系数的四转子 Schrödinger 算子归到等幅情形。

## 平方势的等幅极值

在 $m$ 个独立的单位圆上，记
$$
     L(a)=\tfrac14\sum_{j=1}^m\partial_{\theta_j}^2+
                      \left(\sum_{j=1}^m a_j\cos\theta_j\right)^2 ,
             \qquad a\in \mathbb R^m.
$$
固定 $S=\sum_j a_j^2$，谱顶最大值在所有 $a_j=\sqrt{S/m}$ 处取得。

先说明圆 Brown 运动的一个性质。取平稳的圆角 $\theta(t)$，生成元为任意正倍数的 $\partial_\theta^2$，记 $s=(\cos\theta,\sin\theta)$。在任意时刻表上，
$$
       \mathbb E\prod_{j=1}^{2l}s_{i_j}(t_j)
              =\sum_\pi b_\pi \prod_{uv\in\pi}\delta_{i_u i_v},
                         \qquad b_\pi\ge0,                           \tag{1}
$$
和遍历完全配对；奇数阶为零。为证明，按时间从后向前取条件期望。每一步将处在同一时刻的 $r$ 个向量同时旋转。在它们的对称张量上，记 $J$ 为转角 $\pi/2$ 的矩阵，$\delta=e_1\otimes e_1+e_2\otimes e_2$，则
$$
        \left(\sum_{j=1}^r J_j\right)^2
            =-r^2 I+2\sum_{u<v}|\delta\rangle\langle\delta|_{uv}.
$$
因为 $J\otimes J=|\delta\rangle\langle\delta|-\mathrm{Swap}$，且右侧求和保持对称张量。按非负时间指数化，除正标量外是非负的配对收缩之和。到最早时刻，均匀圆矩由二维实高斯的 Wick 公式除以相应径向矩得到。收缩闭圈只给正因子，这就证明 (1)。

系数可由平移圆角取非负。令 $X,Y$ 为两个独立平稳圆角的余弦，生成元系数为 $1/4$。取独立平稳圆角 $\phi,\psi$，生成元系数为 $1/8$，则可用
$(\cos(\phi+\psi),\cos(\phi-\psi))$ 表示 $(X,Y)$ 的过程律。故
$$
      aX+bY=(a+b)\cos\phi\cos\psi+(b-a)\sin\phi\sin\psi .
$$
对右边任意偶数个时刻的乘积，两条圆运动各用 (1)。两配对的并为交替圈，圈长 $d$ 皆为偶数，在圈上求色恰给
$$
          (a+b)^d+(b-a)^d\le [2(a^2+b^2)]^{d/2}.
$$
把 $a,b$ 同时换成 $\sqrt{(a^2+b^2)/2}$，右边正好取等。其余独立余弦的任意乘积期望皆非负，故全线性和在每份时刻表上的矩只会增加。

对 $\langle 1,e^{t L(a)}1\rangle$ 作有界势的 Duhamel 展开。每一项是上述平稳过程在若干时刻处线性和的平方乘积的积分。因此两系数均衡不减小此量。取 $t^{-1}$ 倍对数的长时间极限，得到谱顶，因紧环面上有非负首本征函数。反复均衡最大、最小平方系数，再用连续性，即得所称极值。

## 四个转子的界

设 $m=4$，以 $\mu(S)$ 表示等幅谱顶。取
$$
 b=12/25,\qquad
 d_*(\beta)=1/\beta+3\beta/8,\qquad
 \lambda(\beta)=d_*(\beta)+9/(8d_*(\beta))-2.
$$
有
$$
     \boxed{\quad
        \lambda(\beta)\mu\big(\beta^2 x(4-x)\big)\le .97 x
                \quad(0<\beta\le b,\quad 0\le x\le4).\quad}          \tag{2}
$$
$\mu$ 是凸增函数，$\mu(0)=0$。而 $\beta^2\lambda(\beta)$ 递增，其导数为
$$
       1-4\beta+
       \beta^2\left(9/8+9(24+3\beta^2)/(8+3\beta^2)^2\right)
$$
且括号大于四。因此只证 $\beta=b$ 即够，此时 $\lambda(b)<.761$。

以下给出有理数证书。等幅时势为 $S(\sum_j\cos\theta_j)^2/4$。只看总 Fourier 荷为偶数的带，因为同时平移 $\pi$ 保持势，而谱顶可由非负首本征函数对该平移平均后取得。在此带用 $P$ 截到 $|n|_1\le12$。在余带上，动能至多 $-49/4$，势范数至多 $4S$，且只有 $|n|_1=12$ 的内端能连到余带。对 $0\le S\le30/32$ 有
$$
        (4S)^2/(49/4-4S)\le2 .
$$
所以在 $P L P$ 上给 $|n|_1=12$ 的对角元加二后，所得矩阵谱顶即为原谱顶的上界。直接配方即可。

在 $S=j/32$，下列 $L[j]/1000$ 是此有限矩阵的谱顶上界。$j=0$ 可直接读出。对 $j>0$，找每分量正的向量，作用矩阵后逐项不超过该上界乘原分量。矩阵的非对角元非负，故这是充分的。向量只依赖四个 Fourier 荷的绝对值降序表，以 $X$ 枚举。势的系数由两次有号单位步给出，每条路的权为 $j/512$，出带项在 $u$ 的末位读零。比较时同时乘 $64000$。迭代只用于找正向量，判断用严格整数比较。下列程序使用 Python 标准库。

```python
from collections import Counter
from fractions import Fraction as Q
L=[0,17,35,56,80,108,141,180,225,277,334,397,464,535,608,684,762,
    842,924,1007,1091,1176,1262,1349,1438,1526,1616,1706,1797,1889,1981]
X=[(a,b,c,d) for a in range(13) for b in range(a+1) for c in range(b+1)
   for d in range(c+1) if a+b+c+d<=12 and (a+b+c+d)%2==0]
I={x:i for i,x in enumerate(X)}
def step(x):
    for i in range(4):
        for s in (-1,1):
            y=list(x)
            y[i]+=s
            yield y
A=[Counter(I.get(tuple(sorted(map(abs,z),reverse=True)),-1)
           for y in step(x) for z in step(y)) for x in X]
for j in range(1,31):
    u=[10**40]*len(X)+[0]
    D=[64*L[j]+16000*sum(a*a for a in x) for x in X]
    for _ in range(200):
        v=[125*j*sum(n*u[k] for k,n in A[i].items())+
            128000*(sum(x)==12)*u[i] for i,x in enumerate(X)]
        if all(0<t<d*w for t,d,w in zip(v,D,u)):break
        u=[t//d for t,d in zip(v,D)]+[0]
    else: raise ValueError(j)
    m=Q(32*(L[j]-L[j-1]),1000)
    b=Q(L[j],1000)-m*Q(j,32)
    h=Q(761,1000)
    a=h*m*Q(12,25)**2
    assert b<=0 and max(0,4*a-Q(97,100))**2<=-4*a*h*b
```

程序最后五行对相邻两上界的割线 $m S+b_0$ 验证 $b_0\le0$ 及
$$
          (4a-.97)_+^2\le -4a\cdot .761 b_0,
                       \qquad a=.761 m(12/25)^2 .
$$
于是 $.761(m(12/25)^2x(4-x)+b_0)\le .97x$。割线逐区间控制凸函数，完成 (2)。

## 角势估计

在最大度四的任意有限图上取 $|J_{ij}|\le\beta\le 12/25$。沿用[转移平方差](jacobi.md#两个局部等式)的 $D_i,d_i,Z_i$。设 $Y$ 为有各 $d_iY$ 的 Hilbert–Schmidt 核，记 $z_i(Y)=\|[Z_i,Y]\|$，$\lambda=\lambda(\beta)$。则
$$
   \boxed{\quad
   \lambda\|D_iY\|^2
     \le \frac\lambda4\sum_{j\sim i}\|d_jY\|^2
          +\frac{.97}8\sum_{j\sim i}\big(z_i(Y)^2+z_j(Y)^2\big).
          \quad}                                                     \tag{3}
$$
在角核中取 $\theta=\phi+\tau,\theta'=\phi-\tau$，所有角用独立 Haar，映到原角仍为独立 Haar。$d_j$ 变为 $-i\partial_{\phi_j}$，$[Z_j,\cdot]$ 的乘子模长为 $x_j=2|\sin\tau_j|$，$D_i$ 的乘子除去常相位即为
$$
       \sum_{j\sim i} a_j\cos(\phi_i-\phi_j),\qquad
                      a_j=J_{ij}\sin(\tau_i-\tau_j).
$$
固定所有 $\tau$ 及本点和邻点以外的 $\phi$，再固定 $\phi_i$。令 $y_j=(x_i^2+x_j^2)/2$，$x=\sum_{j\sim i} y_j/4$，不足四项以零补齐。由 $1-y_j/2=\cos(\tau_i+\tau_j)\cos(\tau_i-\tau_j)$，
$$
       S=\sum a_j^2 \le \beta^2\sum (y_j-y_j^2/4)
                              \le\beta^2 x(4-x).
$$
在邻点角上用等幅极值和 (2)，积分即得 (3)。同一推导改用乘子平方至多 $4S$，可将 (3) 首项删去、$.97$ 换成 $2.81$，因为 $16\beta^2\lambda(\beta)\le16 b^2\lambda(b)<2.81$。

## 带权平方收缩

取格点正权 $w_i$，任意相邻两点的比不超过 $1.001$。置
$$
      \mathcal E(Y)^2=\sum_i w_i(\lambda\|d_iY\|^2+z_i(Y)^2),
               \qquad \|DY\|_w^2=\sum_i w_i\|D_iY\|^2 .
$$
则对每个 $p>0$ 和 $\mathcal E(B)<\infty$ 的 Hilbert–Schmidt 输入，有
$$
         \boxed{\quad
            \mathcal E\big(r(p\mathcal T) B\big)
                                      \le2000\,\mathcal E(B) .\quad} \tag{4}
$$
事实上 (3) 取 $.995$ 份，粗界取 $.005$ 份，乘 $w_i$ 求和，得到
$$
                     \lambda\|DY\|_w^2\le .997\mathcal E(Y)^2 .
$$
又因 $\cosh(\log(1/u_0))=1/\beta+(u_0+u_1)/2\le d_*(\beta)$，其中 $u_j=I_{j+1}/I_j$，故[相位估计 (4)](jacobi.md#三对角型的常数)的常数可取 $\lambda$。令 $F=r(p\mathcal T) B$，结合[角动量等式 (2)](jacobi.md#两个局部等式)和三角不等式，
$$
 \begin{aligned}
  \mathcal E(F)
    &\le \sqrt\lambda\big(\|dF\|_w^2+\|d\eta\|_w^2\big)^{1/2}
                                               +\|z(B)\|_w \\
    &\le\sqrt\lambda\big(\|DF\|_w+\|dB\|_w+\|DB\|_w\big)+\|z(B)\|_w\\
    &\le\sqrt{.997}\,\mathcal E(F)+3\mathcal E(B).
 \end{aligned}
$$
故有 (4)。由[零磁化温区上界](temperature.md)，该估计覆盖所取自由端点。可取 $w_i=1.001^{\operatorname{dist}(i,D)}$，在离 $D$ 远处对输出的两个交换子付指数权。输入也要按同一权测量。真圆自旋的局部有界算子在余点有恒等因子，尚不能代入这一估计。
