# 用平面一条复轴的对偶系数先消掉后裔

**研究推导，待复核。** 取[高自旋双标记](legendre.md)的 $E$ 和实矩阵 $X$，取 Hilbert–Schmidt 范数 $\|X\|=1$。以下 $m$ 为平面角频率，整数，$X^t=(-1)^m X$。把径向态按该频率和总能量 $\lambda$ 展开，$\tau=\lambda-m$ 在本页称为平面扭度。记 $\mathfrak a_m$ 为双标记径向准备的非负谱权，变量为 $\tau$。约定为
$$
      \int r^\tau d\mathfrak a_m(\tau)
                  = r^{-m}[w^m]\, F_X(r,(w+w^{-1})/2).
                                                                    \tag{1}
$$
这由[角展开](matrix.md)直接读出。特别 $h_l b_{\lambda,l}$ 是自旋 $l$ 对 $m=l$ 的贡献，$h_l=4^{-l}\binom{2l}l$。

## 一条复轴上的最低态

在 $x_1,x_2$ 平面上取保持 $\tau$ 不变、角频率升一的平移 $P$ 和其伴随 $K$。取 $b=(\lambda+m)/2$，则 $[K,P]=2b$，$[b,P]=P$。这正是[平面复轴升带](../stress/anomaly.md#只沿一个复坐标升带)的一组。对给定 $\tau$，在每个能量把 $P$ 的像正交分出，余下为 $\ker K$。写 $\mathfrak u_m$ 为 (1) 在这份 $\ker K$ 上的谱权。三维初级必在其中，尚可能含另外两平移方向产生的后裔。

给定 $b>0$，定义
$$
  c_n(b)=\frac{(1/2)_n(b)_n}{n!(b+1/2)_n},\qquad
              F_b(v)=v^b\sum_{n\ge0} c_n(b)v^{2n}.
$$
则在固定 $\tau$ 处，每份 $\mathfrak u_j$ 向 $\mathfrak a_{j+2n}$ 的贡献是 $c_n(j+\tau/2)\,\mathfrak u_j$。确实在 $\ker K$ 上的 $P^s$ 范数平方乘 $s!(2b)_s$。在按距离幂定标的对称双点内端上，$K$ 的零阶作用被抵消，按该文 (5) 取 $K^s$ 后再投 $\ker K$，只剩 $(1-z^2)^{-b}$ 的第 $s$ 项乘 $s!$ 及半径幂。因此 $s=2n$ 时范数权恰为 $c_n(b)$，其余为零。这里该文只需沿一个复方向的共同平移消失。真空另计，不升带。

## 三角逆

设 $m\ge1$，$b=m+\tau/2$。则
$$
 \boxed{\quad
   d\mathfrak u_m(\tau)=
       \sum_{n\ge0,\;2n<b} d_n(b)\,d\mathfrak a_{m-2n}(\tau),
 \quad
 d_0(b)=1,\qquad
 d_n(b)=c_n(1-b)-c_{n-1}(1-b)
             =-\frac{b-2n}{2n(b-n-1/2)}c_{n-1}(1-b).
       \quad}                                                       \tag{2}
$$
第二式用于 $n\ge1$。所有实际出现的 $2n<b$，因为非真空的起始权 $b-2n\ge1/2$。各分母都不碰零。实际求和对每个 $\tau$ 有限。为验证，置 $D=v\partial_v$，
$$
              L=D^2-\frac{1+v^2}{1-v^2}D .
$$
逐项递推给 $L F_b=b(b-1)F_b$。相对于取常数项的配对权 $(1-v^2)/v$，$L$ 形式自伴，因为 $L$ 为该权的倒数乘 $D((1-v^2)D/v)$。因此
$$
        [v^0]\,\frac{1-v^2}{v} F_{1-b}(v) F_{b-2n}(v)
                             =\mathbf1_{n=0}.
$$
确实 $n\ge1,\ b>2n$ 时两个本征值不同，分部积分只对整数次 Laurent 积进行。$F_{1-b}$ 只须用到第 $n$ 级，即使更高阶有共振也不影响。左式给出的正是 (2) 乘回原三角阵。所有非对角逆系数严格负。

## 冻结权与半幂抵消

先把 (2) 中 $b$ 换成与扭度无关的 $b_*=m+3$，并只留 $2n\le m$。令
$$
        D_m(z)=\sum_{n=0}^{\lfloor m/2\rfloor}d_n(b_*)z^n.
$$
下文 $D_m$ 是多项式，与微分算子 $D$ 不同。则
$$
   \begin{aligned}
    |d_n(b)|&\le C n^{-3/2},&
     |\partial_b d_n(b)|&\le C n^{-1/2} b^{-2}
                         &&(n\ge1,\ b\ge2n),\\
          |D_m(z)|&\le C\{m^{-1/2}+|1-z|^{1/2}\}
                         && &&(|z|\le1).
   \end{aligned}                                                     \tag{3}
$$
确实
$$
         c_n(1-b)=h_n\prod_{j=1}^n \frac{b-j}{b-j-1/2}
                        \le C (n+1)^{-1/2} .
$$
对数导数绝对值至多 $C n/b^2$。再对 (2) 的显式前因子求导即得前两项。由望远镜 $D_m(1)=c_{\lfloor m/2\rfloor}(1-b_*)$。余项使用 $|1-z^n|\le\min(2,n|1-z|)$ 即得。

对 $p=4,5$，还要用
$$
        \sum_{2n\le m} d_n(b_*) (m-2n)^p
               =K_p m^{p-1/2}+O_p(m^{p-1}),
        \quad K_p=\frac{p\Gamma(p/2)}{\Gamma((p+1)/2)} .           \tag{4}
$$
分部求和后左边为
$$
        \sum_{2n\le m} c_n(1-b_*)
           \{(m-2n)^p-(m-2n-2)_+^p\}.
$$
$n\ge1$ 上按乘积取对数或 Gamma 比，
$$
          c_n(1-b_*)=
            \frac{1+O(1/n)}{\sqrt{\pi n}}
                           \sqrt{\frac m{m-n}}
$$
在 $n\le m/2$ 一致。括号内可换成 $2p(m-2n)^{p-1}$，误差至多 $C_p m^{p-2}$。漏掉 $n=0$ 的代价为 $O_p(m^{p-1})$。缩放后 Riemann 和给出
$$
        \frac{2p}{\sqrt\pi}\int_0^{1/2}
                 \frac{(1-2x)^{p-1}}{\sqrt{x(1-x)}}\,dx=K_p .
$$
被积函数在这半段递减，误差至多首小段积分 $O(m^{-1/2})$，即 (4)。特别 $K_4=16/(3\sqrt\pi),\ K_5=15\sqrt\pi/8$。

## 冻结后在圆上先相消

记有号测度
$$
      \widehat\mu_m=m^{-9/2}\sum_{2n\le m}
                           d_n(b_*)\,\mathfrak a_{m-2n}.
$$
在[扭度变换 (1)](transform.md)所用的 $r$ 范围内，有
$$
 \boxed{\quad
     \int r^\tau d\widehat\mu_m=
        \sum_{s\ge0} P_{m,s}r^{6+2s}
           +\frac{K_4}{m}\frac{\Psi(r)}{\sqrt{1-r^2}}
                                     + O(m^{-1-\kappa}r^{-C}) .
       \quad}                                                       \tag{5}
$$
$\Psi$ 为[应力主项 (4)](transform.md#对复角边界展开定量)，取 $\kappa>0$ 足够小。系数 $P_{m,s}$ 对 $s$ 至多固定多项式增长，且
$$
             P_{m,s}=128\sqrt\pi\binom{s+5}5+O_s(m^{-1/2}).        \tag{6}
$$
用 $v=rw$，(5) 的左边是 $D_m(v^2)F_X(r,(w+w^{-1})/2)$ 的 $v^m$ 系数除以 $m^{9/2}$。对扣除断开项的部分，按[高自旋的边界估计](transform.md#对复角边界展开定量)取 $|v|=1-1/m$。减掉 $v=\pm1$ 两个主部后，在右半圆上界为 $C r^{-C}|1-v|^{-5+\kappa}$，左半圆同样。先乘 $D_m(v^2)$，按 (3) 多出 $O(|1-v|^{1/2})$ 或 $O(|1+v|^{1/2})$，故总角积分至多 $C r^{-C}m^{7/2-\kappa}$。这里必须先在圆上抵消，若对每一枚余项分别用绝对值会多半幂。

两主部共同的系数是
$$
    2C(r)\sum_{2n\le m}d_n(b_*)\binom{m-2n+4}4
      =\tfrac1{12}C(r)\{K_4 m^{7/2}+O(m^3)\},
$$
$C(r)$ 为[复角式 (5)](legendre.md#复角的两个边界点)，且 $C(r)/12=\Psi(r)/\sqrt{1-r^2}$。较低次数只需用 $\sum|d_n|\le C$。断开项除去常数后给
$$
       P_{m,s}=\frac{2\cdot4^6}{m^{9/2}}
                    \binom{s+5}5
            \sum_{2n\le m}d_n(b_*)\binom{m-2n+s+5}5 .
$$
按 (4) 的 $p=5$ 项及其余低阶的绝对值界得 (6)。真空在 $m-2n=0$ 的额外常数乘 $m^{-9/2}d_n(b_*)$ 计入余项。这样证明了 (5)。

最后记一个不作逆运算的粗式。对 $k\ge1$ 且 $k\equiv m\bmod 2$，测度 $k^{-5}\mathfrak a_k$ 也满足[扭度变换 (1)](transform.md)的形式。把应力项 $\Psi$ 改成 $\Psi/\sqrt{1-r^2}$，断开项的系数改成
$$
               \frac{2\cdot4^6}{k^5}\binom{k+s+5}5\binom{s+5}5 .
$$
这是[同一圆估计](transform.md#对复角边界展开定量)只取第 $k$ 个 Laurent 系数的直接结果。此处没有对 $d_n$ 作导数的误差。[下一页](window.md)在具体测试上回到未冻结的正测度。
