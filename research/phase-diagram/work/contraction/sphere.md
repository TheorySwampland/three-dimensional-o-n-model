# 任意正球面卷积对算术与几何平均差的最佳收缩系数

研究推导，待复核。取整数 $N\ge2$，$\sigma$ 为 $S^{N-1}$ 上的均匀概率，$A f=\int f\,d\sigma$，$M f=\exp\int\log f\,d\sigma$。对任意严格正连续函数 $K:[-1,1]\to(0,\infty)$，置
$$
     T_K f(x)=\int K(x\cdot v)f(v)\,d\sigma(v),\qquad
     A_K=A_v K(x\cdot v),\qquad M_K=M_v K(x\cdot v).
$$
后两数与 $x$ 无关。这里不要求 $K$ 递增、对数凹或有正的球谐展开。

## 定理

对任意正连续函数 $f$，
$$
        \boxed{\qquad
             M(T_K f)\ge M_K A f+(A_K-M_K) M f.
             \qquad}                                               \tag{1}
$$
因此归一卷积 $P_K=T_K/A_K$ 对 $A-M$ 的最优收缩系数是
$$
       1-\frac{M_K}{A_K}
         =\sup_{f>0,\ f\text{ 不恒定}}
                      \frac{A(P_Kf)-M(P_K f)}{Af-M f}.
$$
最优性用[单边证明](mean.md#结论)中趋于一点质量的函数，$T_K f$ 一致趋于 $K$ 的相应平移。等价的对偶形式是
$$
         \boxed{\quad
          M(T_K f-M_K M f)\ge(A_K-M_K) M f .
          \quad}                                                     \tag{2}
$$
此式允许几何平均内的函数在个别点消失。对于单边 $K(c)=e^{Jc}$，$M_K=1$，恢复[球面边核的不等式](mean.md)。两端配分核无论内部是否串并都可直接使用 (1)，系数取其真实球面几何平均。

## 一次降维以后仍留一个原维数的卷积

圆周情形见[圆周的通用形式 (2)](network.md#圆周的通用形式)。以下 $N\ge3$，假设较低一维已证。反复使用 $M(f+g)\ge Mf+Mg$ 及其积分形式，见[随机平面证明](mean.md#由一张随机平面回到原球面)。

取均匀的 $e\in S^{N-1}$，再在 $e^\perp$ 的单位球面均匀取 $u$。置 $E=\operatorname{span}(e,u)$，$x$ 在 $E$ 的单位圆上均匀。$x$ 的边缘是 $\sigma$。记
$$
       a=|\operatorname{proj}_E v|,\quad
       b(a)=\operatorname{Av}_\theta K(a\cos\theta),\qquad
       d(a)=\exp\operatorname{Av}_\theta\log K(a\cos\theta),
$$
这里对一周取均匀平均。给定 $v$ 的 $E^\perp$ 投影，$f$ 在余下圆周上的几何平均记为 $m_E(v)$。用圆周不等式和超可加性，
$$
      M_{x|E}(T_K f)\ge
          A_v[d(a)f(v)]+ A_v[(b(a)-d(a))m_E(v)] .                   \tag{3}
$$
记 $D=A_v d(a)$，它与 $E$ 无关。第二项关于 $e,u$ 的几何平均至少为 $(A_K-D)Mf$。确实，权 $b(a)-d(a)$ 非负，固定 $E$ 取 $v$ 平均与固定 $v$ 取 $e,u$ 平均均等于 $A_K-D$。除去总质量后用 Jensen，因权在条件圆周上恒定，带权的 $\log m_E(v)$ 可换成 $\log f(v)$。总质量为零时直接去掉这一项。

对第一项先固定 $e$，以
$$
           v=t e+\sqrt{1-t^2}\ w,\qquad w\in S^{N-1}\cap e^\perp
$$
分解。在 $t$ 的球面坐标分布 $\tau_N$ 下，$w$ 条件均匀。给定 $t$，$d(a)$ 是 $e^\perp$ 内的卷积核
$$
       K_t^{\rm low}(u\cdot w)
                   = d\left(\sqrt{t^2+(1-t^2)(u\cdot w)^2}\right).
$$
将此核在低维球面上的算术和几何平均分别记为 $D(t)$ 和 $K_1(t)$。用归纳假设，再对 $t$ 用超可加性，
$$
   M_{u|e} A_v[d(a) f(v)]
       \ge T_{K_1}f(e)
           +\int (D(t)-K_1(t)) M_{w|e} f(t e+\sqrt{1-t^2}\ w)
                                                  \,d\tau_N(t) .
$$
对 $e$ 取几何平均。第二项按同一带权 Jensen 至少是 $(D-A_{K_1}) M f$，因为固定每个 $t$，再抽 $e,w$ 后 $v$ 边缘仍均匀。合并 (3) 得
$$
        M(T_K f)\ge M(T_{K_1} f)+(A_K-A_{K_1}) M f.                  \tag{4}
$$
这里 $K_1$ 仍是原 $N$ 分量球面上的正连续卷积核。

## 同维迭代

具体地，$\log K_1=L\log K$，其中
$$
    (L g)(t)=\mathbb E\,
       g\left(\sqrt{t^2+(1-t^2)U_1^2}\cos\theta\right),
$$
$U_1$ 为 $N-1$ 分量单位球面的第一坐标，$\theta$ 独立均匀。$L$ 保持 $\tau_N$ 平均，由上节 $x\cdot v$ 的无条件分布即得。每个 $t$ 的转移测度都支配 $[-1/4,1/4]$ 上的同一份严格正的常数密度。只须限制到 $|U_1|\ge1/2$，此时 $\cos\theta$ 前的系数在 $[1/2,1]$ 内。扣去这份公共测度可知
$$
          \operatorname{osc}(Lg)\le (1-c_N)\operatorname{osc}(g)
                         \qquad(c_N>0).
$$
因此 $K_j=\exp(L^j\log K)$ 一致趋于常数 $M_K$。对 (4) 望远镜相加，累积的系数为 $A_K-A_{K_j}$，令 $j\to\infty$，得到 (1)。

## 对偶

取非负余量
$$
                 R_f=T_K f-M_K M f .
$$
逐点 Jensen 保证 $R_f\ge0$。在 (1) 中将 $f$ 换成任意正的 $g$，用 $A(g T_K f)=A(f T_K g)$ 得
$$
         A(gR_f)\ge (A_K-M_K) Mf\,Mg .
$$
因此 $M R_f\ge (A_K-M_K) Mf$，可取 $g=(R_f+\delta)^{-1}$ 再令 $\delta\downarrow0$。此式亦可反推 (1)。
