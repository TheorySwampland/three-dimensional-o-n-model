# 一枚磁点的光面二次矩方差

**研究推导，待复核。** 取[小半径系数](coefficient.md)的三维零场自由 XY、W、$d,H,Q=R^2$、$g_t=e^{-tH}\gamma$。归一 $g=g_1$ 使 $\|g\|=1$，所有 $g_t$ 和 $\gamma$ 一同乘常数。仍记 $I$ 为磁一次的质量嵌入。写
$$
              m=Q[g],\qquad V_g=\|Qg\|^2-m^2 .
$$
各阶半径矩由[一次谱序](../atlas/causal.md#三种半径)有限，$m\le d/2$。下文不需要压强、非零标准部分或角向算子域。

## 结论

有严格正的一阶矩及方差下界
$$
 \boxed{\qquad
          m>0,\qquad V_g-\frac{m^2}{d}
                  =\|Qg-(2m/d)(d-H)g\|^2\ge0.
        \qquad}                                                     \tag{1}
$$
方差下界取等就有全阶磁共形。特别不必另行预设一阶矩取到最大值。

取右楔的模带中点磁点 $\psi=\Delta_W^{1/4}\phi(1,-1,0)\Omega$，按[点磁制备](probe.md#点磁制备的精确系数)定义，以下期望按 $\psi$ 归一。$Q_0=P_{y^2}$ 是对整张光面平移的二次剖面读数。则同一检验化为
$$
 \boxed{\quad
      \mathbb E_\psi Q_0>\tfrac14,\qquad
      \operatorname{Var}_\psi(Q_0)
          \ge \tfrac18+\frac{(\mathbb E_\psi Q_0-1/4)^2}{d}.
        \quad}                                                       \tag{2}
$$
第二项取等即足够。尚未在 XY 证明反向的二阶矩比较。

## 排除整个一次空间落在零半径

若 $m=0$，则 $R g=0$，由伸缩有 $R g_t=0$ 对一切 $t>0$。这些向量在磁一次重数空间的像中全备，因为一次质量函数为 $e^{-tm^2/4}$，可用 Laplace 唯一性。故物理第一实磁分量的全部一次向量都落在 $p=P_v>0,\ R=0$ 的单点空间。

对右楔任意实紧支 Gevrey 窗 $f$，取[本质自伴磁场](../modular/local.md#结论)的闭包 $X=\phi(f)$，它隶属于右楔代数 $\mathcal M$。由标准实空间及上述零半径性质，$\eta=X\Omega$ 满足[单点能量高斯场](../modular/weyl.md#结论)的条件，存在同样隶属于 $\mathcal M$ 的自伴 $\Phi(\eta)$，真空分布为中心高斯且 $\Phi(\eta)\Omega=\eta$。这已迫使 $X=\Phi(\eta)$。事实上在 $\mathcal M'\Omega$ 上两算子由隶属性有同一作用，而该稠密集是 $\Phi(\eta)$ 的解析向量集，见[高斯生成元的核心](../modular/weyl.md#生成元与协变)。故同一限制本质自伴，无需先假定 $X$ 有高斯律。

因此任意多个这样的窗都满足同一份 Weyl 关系及联合高斯矩，顺序保留。任意有限个紧支窗都能共同平移到右楔，故第一实分量的全部 Wightman 截断四点为零，先对 Gevrey 窗再由分布连续性推广。这与[W 下非零的磁截断四点](../normalization.md#只需要哪一种唯一性)矛盾。故 $m>0$。事实上
$$
                            \ker R\cap\operatorname{ran}I=0 .
$$
由[解析嵌入](../atlas/causal.md#有方向的嵌入)，若一次重数中有非零向量完全落在零半径，解析向量 $u$ 在正测度边值集上为零。对其每个标量分量用有界全纯函数的边界唯一性就会有 $u\equiv0$，回到上面的矛盾。这里只排除交集，不主张两个子空间正交。

## 方差等号不能只改半径的单位

由伸缩 $Q[g_t]=t^{1-d}m$。对 $t$ 求导，
$$
              \Re\langle Hg,Q g\rangle=\tfrac{d-1}2m .
$$
配对合法，因 $g_t$ 在 $R$ 图范数可微。可先在一次空间对质量高斯及其温度导数用[一次微分式](../atlas/causal.md#标量的一次坐标)，再用谱序控制 $R$ 矩。由磁谱
$$
       \langle g,H^n g\rangle=2^{-n}(d)_n,\qquad
       \|(d-H)g\|^2=\tfrac{d(d+1)}4 .
$$
故 $\Re\langle(d-H)g,Qg\rangle=(d+1)m/2$，展开平方即给 (1)。

设等号成立，置 $\lambda=2m/d$，则 $Qg=\lambda(d-H)g$。由伸缩，$Qg_t=\lambda(dt-t^2 H)g_t$，且 $\|Qg_t\|^2=t^{2-d}\|Qg\|^2$。因此 $Q g\in\operatorname{Dom}H$，并有
$$
              \Re\langle H g,Q^2 g\rangle
                         =\tfrac{d-2}2\|Qg\|^2 .
$$
由[径向切开式](../copy/harmonic.md#半径截断的基本式)得
$$
       H[Qg]-\Re\langle Hg,Q^2g\rangle = Q[g].
$$
确实先将 $Q$ 光滑截断到 $r^2$ 的有界部分，导数至多 $2r$，截断差也用同一切开式，以 $Q^2g$ 和 $Rg$ 的尾部给 $H$ 图 Cauchy。代入前式与 $Qg=\lambda(d-H)g$ 得
$$
       m=\lambda^2
         \left(H[(d-H)g]-\tfrac{d-2}2\|(d-H)g\|^2\right)
         =\lambda^2\,d/2 .
$$
另一方面 $m=\lambda d/2>0$，所以 $\lambda=1$，$m=d/2$。由[磁高斯取等](../copy/oscillator.md#高斯向量和半径误差)即得全阶共形。

## 转成物理点的读数

在 $p,k$ 纤维，$\psi_{p,k}=c e^{-p-k^2/(4p)}g_{1/p}$，而 $Q_0=pY^2+pQ$，$Y=-i\partial_k$。条件于 $p$，两项独立，归一分布各自不依赖 $p$。第二项由伸缩正是 $g$ 上的 $Q$。第一项直接作 Gaussian Fourier 变换，$Y$ 为方差 $1/(4p)$ 的中心高斯，故 $pY^2$ 的均值和方差分别为 $1/4,1/8$。对 $p$ 积分仍给这两份独立的和，证明 (2)。

## 一次任意尺度的共线检验

还可将 (1) 换成一个不含导数的条件。只要对某个 $u>0,\ s>0$ 有
$$
                              e^{-uQ}g=c g_s
                                                                    \tag{3}
$$
就有全阶磁共形。这里既不预设比例 $c$，也不预设两个参数之间的关系。由[实际磁迹](../copy/drift.md#在整步上读取磁点) $\gamma(e^{-uQ}g)=\gamma(g)$，所以 $c=s^d$。再由 $m>0$ 得 $s^d=\|e^{-uQ}g\|^2<1$。

记 $P(x)=\|e^{-xQ}g\|^2$，$a=(1/s-1)/u>0$。由 (3) 和伸缩，
$$
            P(x+u)=s^d P(sx),\qquad
            e^{-(s^{-n}-1)Q/a}g=s^{nd}g_{s^n}.
$$
后一式按伸缩迭代。故
$$
      F(y)=e^{dy}P((e^y-1)/a)\qquad(y>0)
$$
是实解析函数，满足 $F(y+\log(1/s))=F(y)$。它按该周期延拓到整条实轴。把迭代式与 $g$ 配对，得
$$
           F\left(\log\frac{1+s^n}{2s^n}\right)=1 .
$$
由周期性，$F(\log((1+s^n)/2))=1$，这些点在 $-\log2$ 聚集。故 $P(x)=(1+ax)^{-d}$。前两阶导数马上给 $V_g=m^2/d$，用 (1) 即得证。特别 (3) 中的尺度也只能是 $s=1/(1+u)$。
