# 球面磁矩的常数与高荷跃迁上界

**条件定理，研究推导待复核。** 取[相邻荷](adjacent.md)的假设和[薄球层](thin.md)的概率面积归一。$Z$ 二点为 $|x-y|^{-2h}$，$h=\Delta$。置
$$
 M=\int_{S^2} Z(u)\,d\omega(u),\quad X=\Re M,\quad
            p=\frac2h,\qquad \rho=\frac{2}{2-h}.
$$
$D$ 是径向伸缩能量，$E_\Lambda=\mathbf1_{[0,\Lambda]}(D)$。则
$$
 \begin{aligned}
  a&=\lim_{t\to\infty} t^{-\rho}\log E e^{tX}\in(0,\infty),\\
 \|M\|_n&=(1+o(1))\, (a\rho)^{1/\rho}(n/e)^{1/p},\\
 \boxed{\quad\|E_\Lambda M^q E_\Lambda\|
      \le \big[C(q+(1+\Lambda)^{2/3})^{h/2}\big]^q\quad}
       &\qquad(q\in\mathbb N,\ q\ge1,\ \Lambda\ge0).
 \end{aligned}                                                     \tag{1}
$$
最后一式中 $M^q$ 是在同一张球面一次插入的乘积。特别用[大荷主项](../current/stereo.md) $L_j\asymp j^{3/2}$，有
$$
 \boxed{\qquad
       f_j\le C j^{h/2},\qquad
       |\langle O_{j-q}(0) M^q \bar O_j(\infty)\rangle|
                    \le (C j^{h/2})^q\quad (1\le q\le j).
 \qquad}                                                           \tag{2}
$$
而球面底层重叠还满足
$$
     \limsup_{k\to\infty} k^{-h/2} B_k^{1/k}
                     \le (a\rho)^{1/\rho}(2/e)^{h/2}.               \tag{3}
$$
这些上界未用各荷次层的谱隙。下界 $B_k\ge e^{-C k\log(2k)}$ 由[薄层重叠](../current/overlap.md)和[同号折叠](thin.md)合得，两侧对 $k\log k$ 项的系数尚有差距。

## 球面压强与矩

球面磁迹在普通二阶空间存在。用光滑薄层逼近，二点有可积的角向控制 $C|u-v|^{-2h}$，因为 $h<1$。逐色 Wick 又保证任意有限阶和磁指数的逼近。磁核的共形变换由此传给球面迹与平面迹的有界紧支窗，避开变换极点即可。此处平面迹亦可用原格单层极限，由[全列磁归一](../../../ising-to-o-n/work/xy-cft/normalization.md)及同一二点逼近，两种做法在磁矩下相同。

在球面北极外用立体投影，写 $\lambda(x)=2/(1+|x|^2)$。变换到平面后的实磁腿是 $\Re Z$，窗为 $g(x)=\lambda(x)^{2-h}/(4\pi)$。记[面磁强场压强 (1)](../../../ising-to-o-n/work/xy-cft/screen/tail.md)对这个实腿单位给出的常数为 $a_2$。在 $|x|\le R$ 上应用该式。余下球冠用另一极的立体投影，同样为有界紧支窗。故
$$
            a=a_2\int_{\mathbb R^2}|g|^\rho
              =a_2 (4\pi)^{1-\rho}.
$$
具体说，记两片磁迹为 $U_R,V_R$。同向 Ginibre 使联合对数下限至少为两片之和。Hölder 以权 $1-\epsilon,\epsilon$ 给上限，分别付 $(1-\epsilon)^{1-\rho}$ 和 $\epsilon^{1-\rho}$。先令 $R\to\infty$ 消去第二片，再令 $\epsilon\downarrow0$。这里 $\lambda^{(2-h)\rho}=\lambda^2$，故每片的系数恰与面积成比例。

取 $t=(n/(a\rho))^{1/\rho}$。由 $x_+^n\le(n/(et))^n e^{tx}$ 和对称性得到实腿矩上界。在按 $e^{tX}$ 归一倾斜的律下，$tX/n\to1$ 依概率成立。事实上对固定小的正负 $b$，
$$
    \frac1n\log E_t e^{btX}
                    \longrightarrow \frac{(1+b)^\rho-1}{\rho},
$$
右侧在零处导数为一，两侧各用一次指数界即可。把此律限制于 $|tX/n-1|<\epsilon$ 再撤去倾斜，得到同一主项的下界。由内部旋转，$\|X\|_n/\|M\|_n$ 为圆周均匀角余弦的 $n$ 范数，趋于一，故得 (1) 第二式。

## 任意谱带上的球面插入

令 $0<d\le1$，插入实源 $e^{tX}$ 的切面放在长度 $d$ 的径向柱段正中。对一切实 $t$，
$$
       0\le e^{-dD/2}e^{tX}e^{-dD/2},\qquad
       \| e^{-dD/2}e^{tX}e^{-dD/2}\|
                    \le \exp(Cd^{-2}+C|t|^\rho).                  \tag{4}
$$
右端中 $e^{tX}$ 指切面乘法的二次型。为说明其界，先取正的平滑径向平均，支在 $|s|\le d/8$，磁腿取 $Z_c(s,\omega)=e^{sh}Z(e^s\omega)$，径向剖面关于零偶。按[重复球壳 (2)](../current/odd.md#重复球壳)，复制 $m$ 个相隔 $d$ 的插入，联合磁指数期望不超过单份的 $m$ 次幂乘 $\exp(Cmd^{-2})$。该比较只用支撑间距和同向场，允许任意剖面高度，负 $t$ 用内部旋转。固定 $m$ 令剖面收窄得到同一估计。对内端任意有界磁读数与其径向共轭，作[反射加倍](../current/odd.md#在固定场强先令层数趋于无穷)，消去两端上确界，得 (4)。其中 $\log E e^{tX}\le C |t|^\rho$ 在小场由二阶矩给出，在大场用第一式。

按[球面分隔](../../../ising-to-o-n/work/xy-cft/entropy/domain.md#球面与立方体)及[径向等距](../../../ising-to-o-n/work/ising-iii/germ.md#正交投影与径向-hilbert-空间)，球面切面的径向态为真磁芽的二阶函数，$M$ 是同一芽可读的迹。故 (4) 对单位向量 $v\in E_\Lambda\mathcal H$ 给
$$
      E[|v|^2e^{tX}]\le \exp(d\Lambda+Cd^{-2}+C |t|^\rho).
$$
具体用 $e^{dD/2}v$ 放在两端，先在有界读数上逼近，再用非负权的下半连续性。内部旋转给虚部同一界。令 $d=(1+\Lambda)^{-1/3}$，对四个有符号分量分别用指数界，优化 $|t|$，于是
$$
          E[|v|^2\mathbf1_{\{|M|\ge x\}}]
                 \le \min(1,4e^{C(1+\Lambda)^{2/3}-c x^p}).
$$
从 $x=C_0(1+\Lambda)^{2/(3p)}$ 起右侧至多 $e^{-c x^p/2}$，积分给
$$
     E[|v|^2 |M|^q]\le \big[C(q+(1+\Lambda)^{2/3})^{1/p}\big]^q .
$$
任意两枚单位态的混合项用权 $|M|^q$ 的 Cauchy 即得 (1)。切面配对与分离点态的积分一致，可先保留半段缓冲，用普通磁词逼近两端。乘法的连续性由 (4) 支配，点态用[纯正磁词的底层投影](../../../ising-to-o-n/work/xy-cft/surface/positive.md#非零的纯磁测试)在两端径向逼近。球面磁腿的多重积分也可用光滑层先求极限，(4) 的同一估计和固定几何二点矩使配对一致。

取 $v$ 为底层重荷，另一端取对应低荷，即得 (2)，单磁腿角平均等于任一方向的三点值。最后只取真空与 $k$ 荷，在球面用一次 Cauchy 得 $B_k\le\|M\|_{2k}^k$，得到 (3)。
