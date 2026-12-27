# 一个单位盘上全部物理径向低态的定量读出

**研究推导，待复核。** 取[物理共形表示](../fixed/group.md#结论)的任一不动磁聚点。在完整物理空间 $\mathcal K$ 上，记
$$
   M_r=\mathcal R(\{|y|<r\}),\qquad
   B=-(2\pi)^{-1}\log\Delta_{M_1},\qquad
   D=D_{\rm p},\quad E_L=\mathbf1_{[0,L]}(D),\qquad
   J(X)=e^{-\pi B/2} X\Omega\quad(X\in M_1).
$$
本页的 $J$ 是盘模四分之一次幂的读数，取物理平面坐标。限制在磁空间并搬到球内正是[磁盘读数](../fixed/cayley.md#映射)。$S_u$ 按长度乘 $e^u$ 伸缩，$S_u=e^{iuA}$。

## 结论

存在场无关的 $C$ 使任意 $0<r\le1$、$L\ge0$ 有
$$
 \boxed{\qquad
    \{E_L J(X): X\in M_r,\ \|X\|\le1\}
       \ \supset\,
    \big\{v\in E_L\mathcal K:\ \|v\|\le
                           r^L e^{-C(1+L)^2}\big\}.
   \qquad}                                                         \tag{1}
$$
而 $\|J(X)\|\le\|X\|$。在单位盘上把 $J(X)$ 换成 $X\Omega$，仍有 (1) 的下界。若只取磁空间中的目标，可以只用真实磁双锥代数。若取[紧群](sector.md#结论)某一特征标中的目标，可在对应荷中取 $X$。给定 $L$，可在整个 $E_L$ 上选取同一线性右逆，范数至多 $r^{-L}e^{C'(1+L)^2}$。

## 放大一次只需线性半径

对 $v\in E_L$ 单位向量，存在 $R=C_0(1+L)$ 和 $X_R\in M_R$，$\|X_R\|\le1$，
$$
                        \|v-X_R\Omega\|\le1/4 .                    \tag{2}
$$
这是[全物理制备 (3)](physical.md#物理低态的统一制备)稍改尺度的结论。该文取物理格距 $1/N$，在 $I_{\rm p}v$ 的代表上有 $\langle1-T_N\rangle\le (2L+1)/N$。应用[任意低能态小片界 (1)](../twoleg/positive.md#结论)时，作为比较的大尺度改取 $\lfloor N/(2L+2)\rfloor$，能量参数可取一。格小片半径取 $\lceil 2N/R\rceil$，故迹距离上界改为 $C((1+L)/R)^\delta$。先取 $C_0$ 充分大再送格距，纯化和物理反演步骤不变。这给 (2)，且可令 $R\ge2$。

## 伸缩和盘模的解析宽度

由[全空间群律](../fixed/group.md#全部物理荷上的盘模量)，在公共光滑域上
$$
    H=D+B,\qquad C_{\rm time}=D-B,\qquad
    P_+=B-iA,\quad P_-=B+iA,
$$
$$
      [D,P_\pm]=\pm P_\pm,\qquad [P_-,P_+]=2D,\qquad P_+^*=P_- .
$$
伴随先按矩阵元读。所有有界径向谱带都由光滑向量构成。事实上[有限秩](purity.md)已给离散性。用 $D$ 的光滑紧支谱乘子选取每个孤立本征值，乘子把表示的公共光滑域送入自身。可用沿 $e^{itD}$ 的快速衰减 Fourier 积分，李代数上的伴随作用有界，因为它是共形时间圆上的伴随作用。任一固定阶群导数均可移入积分。投影后稠密性和有限维性给所称结论。于是 $P_\pm$ 的升降真在这些带上成立，逐单位带由 $\|P_+v\|^2=\|P_-v\|^2+2\langle D\rangle_v$ 得
$$
                         \|P_- E_L\|\le L,\qquad
                         \|P_+ E_L\|\le L+1.
$$

对 $|y|<\pi/2$、$v\in E_L$，有
$$
 \begin{aligned}
      \|e^{yB}v\|^2
          &=\|(\cos y)^{-D}e^{(\tan y)P_-}v\|^2,\\
      \|e^{yB}v\|,\ \|e^{yA}v\|
          &\le e^L(\cos y)^{-L}\|v\| .                            \tag{3}
 \end{aligned}
$$
先按 $y$ 的形式 Taylor 级数，三维李代数的分解为
$$
    e^{y(P_++P_-)}
        = e^{(\tan y)P_+}(\cos y)^{-2D}e^{(\tan y)P_-}.
$$
逐次求导用上述交换式核对右对数导数即可。两端与 $v$ 配对，右侧只余有限个 $\tan y$ 的幂及 $\cos y$ 的实幂，在 $|y|<\pi/2$ 的复盘内全纯。故左边偶次项的正矩级数也于此收敛，按谱单调收敛得 $\langle v,\cosh(2yB)v\rangle<\infty$。这给出一阶及奇次项的所需支配，并把级数恢复为第一式。第 $k$ 项的降后能量至多 $L-k$，所以右边取范数后只付
$$
    (\cos y)^{-L}\sum_{k=0}^{\lfloor L\rfloor}
                      \frac{L^k|\sin y|^k}{k!}\,\|v\| .
$$
$A$ 是 $B$ 经 $e^{i\pi D/2}$ 共轭所得，因为 $P_\pm$ 各乘 $e^{\pm i\pi/2}$。这就证明 (3)。

## 沿伸缩缩回单位盘

令
$$
        a(v)=\sup_{\|X\|\le1,\ X\in M_1}|\langle v,X\Omega\rangle|,
     \qquad f(z)=\langle v,S_{-z}X_R\Omega\rangle
$$
取 $\|v\|=1$，$f$ 从实轴延拓。由 (2) 有 $|f(0)|\ge3/4$。对 $x\ge\log R$，$|f(x)|\le a(v)$。由 (3) 将伸缩移到 $v$，在 $|\Im z|<\pi/2$ 有
$$
           \log |f(z)|\le L(1-\log\cos(\Im z)).
$$
为保留整条带的宽度，取
$$
      F(z)=z-\tfrac12\tanh(z/2),\qquad
      g(z)= f(F(z))\exp[-K(1+L)\cosh(z/2)] .
$$
写 $z=x+iy$，则 $\Im\tanh(z/2)=\sin y/(\cosh x+\cos y)$。在 $|y|\le\pi/2$ 上，$\Im F$ 与 $y$ 同号，且 $\pi/2-|\Im F|\ge c e^{-|x|}$。故可取绝对常数 $K$ 使 $|g|\le1$ 于闭带，且在两端一致趋零。对实轴 $x\ge b:=1+\log R$，$F(x)\ge\log R$，故 $|g(x)|\le a(v)$。

在带内割去 $[b,\infty)$，其在零点的调和测度为
$$
             \omega_b=\frac2\pi\arcsin(e^{-b})\ge c/R .
$$
确实调和函数 $(2/\pi)\Re\arcsin(e^{z-b})$ 在两水平边为零，在缝的两岸为一，取零点附近的反正弦分支。用次调和最大原理，$a(v)=0$ 时先以任意正数上盖，得
$$
   -C(1+L)\le\log|g(0)|\le \omega_b\log a(v),
     \qquad a(v)\ge e^{-C'(1+L)R}\ge e^{-C''(1+L)^2}.             \tag{4}
$$
此处几何使用了任意更小的片仍是单位盘子代数。

## 从真空像到模读数

记 $b(v)=\sup_{\|X\|\le1,\ X\in M_1}|\langle v,J(X)\rangle|$。对每个这样的 $X$，函数
$$
                       \langle v,e^{iz B} X\Omega\rangle
$$
在 $-\pi/4\le\Im z\le\pi/2$ 为有界条带函数，下半由 (3)，上半由真空 Tomita 图及谱 Cauchy 保证。下边界模至多 $e^{C L}$。上边界至多 $b(v)$，因为实盘模流保持整个单位盘代数。由三线式有 $a(v)\le e^{CL} b(v)^{1/3}$，结合 (4) 得 $b(v)\ge e^{-C(1+L)^2}$。

$E_L J$ 在 $M_1$ 单位球上逐矩阵元超弱连续。将 $e^{-\pi B/2}$ 先作有界谱截断可直接得到，撤去时在 $B\le -M$ 用 $\|e^{-\pi B}X\Omega\|=\|X^*\Omega\|\le1$，在 $B\ge M$ 直接用 $\|X\Omega\|\le1$，给共同的指数小误差。所以单位球的像为有限维紧绝对凸集。对偶分离即给 (1) 在 $r=1$ 的结论。$E_L X\Omega$ 同理由 (4) 得出。

## 较小的盘

对 $u\le0$ 有全物理空间的精确关系
$$
                J(S_u X S_{-u})=e^{uD} J(X).                       \tag{5}
$$
为避免在抽象标签上微分 $X$，与任意 $D$ 本征向量 $v$ 配对。对实 $s$ 和 $\xi=X\Omega$，在 $u\le0$ 积分下式
$$
      \partial_u\langle v,e^{isB} S_u\xi\rangle
           =\langle v,(\cosh s\, iA-i\sinh s\,D)e^{isB} S_u\xi\rangle .
$$
右边的生成元按伴随作用在光滑的 $v$ 上。公式由共形李代数在 $e^{isB}$ 下的共轭给出。积分两侧在 $0<\Im s<\pi$ 全纯，因为每个 $S_u\xi$ 都是单位盘内的真空图向量，图两槽范数共同有界。实边唯一性给 $s=i\pi/2$ 处相同的积分式，此时右侧算子为 $D$。在各本征向量上解一阶方程即 (5)。

将 $u=\log r$ 代入，$E_L$ 上 $e^{uD}$ 的最小奇异值至少 $r^L$，故有 (1)。紧群平均可投到对应特征标，保持算子范数上界及所需输出。取不动部再按[磁网相等](../fixed/equal.md)压缩可只用磁双锥。对 $E_L$ 的一组正交基分别选取有界原像，线性延拓只多付秩的平方根，由[径向秩 (1)](purity.md#结论)可吸入 $C'$。
