# 厚壳上的弱报告与单点线性预测

**条件定理，研究推导待复核。** 在[完整盒外预测](outer-local.md)的三维最近邻 XY 磁高斯列上，沿用[漏一块外区](outer-gap.md)的点积核 $C=2c$、频率 $g=\widehat C$ 及 $a_R=X_R/R^3$。取有界坐标开盒 $B$，在其内给定非空紧集 $K\Subset B$。在盒外给定开球 $U\Subset\mathbb R^3\setminus\bar B$。取稍大的坐标开盒 $B'$，使 $\bar B\subset B'$ 且 $\bar B'\cap\bar U=\varnothing$，记 $T=\bar B'\setminus B$。

若磁质量谱不止一点，则存在 $A<\infty$ 和 $\epsilon>0$，使对充分大 $R$ 和**每个** $x/R\in K$，
$$
 \begin{aligned}
     Y_i&=\sqrt{A/R}\,s_i+N_i\qquad (i/R\in T),\\
     \big\|\mathbb E[z_x\mid Y]\big\|_2^2
                  &\ge\|L_{B\cup U,R} z_x\|_2^2+\epsilon a_R .
 \end{aligned}                                                       \tag{1}
$$
$N_i$ 为独立标准二维高斯噪声，与自旋独立。$L_{D,R}$ 是向所有 $j/R\notin D$ 的 $z_j,\bar z_j$ 的闭线性张成空间的投影。故左边只用外壳上逐点精度趋零的报告，右边允许在**全部盒外除一只球以外**读取无噪声的任意线性组合。也可将第一行改为在 $T_R$ 以 $A/R$ 的概率逐点独立保留真自旋，给出所留的表及所选位置，范数对取样也平均。

全壳的报告仍含许多格点。结论仅限制非单质量的磁高斯列，没有推出真实条件预测能由有限个普通磁窗恢复。参照[镜面预测差](../../large-charge/predictgap.md)及[有限镜面窗口](../../non-gaussianity/mirror/window.md)，这里用盒内自由二点的上界处理包围目标的整壳。

## 任意格点线性预测的极限

对 $D=B$ 或 $B\cup U$，定义
$$
      S_D(u)=\sup_{h\in C_c^\infty(\mathbb R^3\setminus\bar D)}
                   \{2(C*h)(u)-C(h,h)\}\qquad (u\in B).
$$
这是连续外窗对单点的预测方差。它在 $B$ 内有限且连续，见[对外窗的梯度界 (4)](outer-point.md#固定一枚外窗)。以下证明
$$
       \sup_{x/R\in K}\left|a_R^{-1}\|L_{D,R}z_x\|_2^2
                                     -S_D(x/R)\right|\to0.           \tag{2}
$$
若某个格距无所列点，上确界取零。此步只用二点收敛和格点的频率、差分估计。

先把 $z_x$ 换成 $R^{-3}\sum_i f(i/R)z_i$，$f$ 是 $B$ 内固定光滑紧支实窗。则 (2) 的对应式成立，右侧换为 $C(f,f)-q_D(f)$，$q_D$ 用[逆能量公式 (4)](outer-gap.md#盒内的逆能量)。下界直接取任一光滑外窗。上界对残差用任一支在 $D$ 内的固定光滑逆能量试探，按[格点配方](outer-gap.md#盒内的逆能量)取极限再优化。由于整体旋转和共轭对称，只需优化 $z_j$ 的实系数。为使用逆能量公式，说明 $D$ 为两块之并时的内逼近。支于 $\bar D$ 的有限能量势仍属于 $L^2$。用截断分开两块时保持能量有限，因 $1/g$ 至多二次增长且
$$
         1+1/g(p+q)\le C_0(1+1/g(p))(1+|q|^2).
$$
这由[逆核分解](outer-gap.md#盒内的逆能量)可见，具体把 $|p+q|^2$ 放大至 $4\max(|p|^2,|q|^2)$。光滑截断的 Fourier 卷积由此有界。两块各向内缩再平滑即可。

还需格点上对任意线性外窗的统一差分界。若 $x/R,y/R$ 同在 $B$ 的一个小内盒，写 $r=|x-y|_\infty/R$，则
$$
                  \|L_{D,R}(z_x-z_y)\|_2\le C r\sqrt{a_R}.          \tag{3}
$$
取光滑 $\chi$ 在小盒的邻域为零，在 $B^c$ 为一。置
$$
                       w(j)=\chi(j/R)(G(x-j)-G(y-j)).
$$
在全部观测点它等于交叉协方差，故 (3) 左边的平方至多为全格逆能量 $E(w)$。按[反频率下界](../../large-charge/positiveobstacle.md#取尺度极限)及格点 Plancherel，
$$
        E(w)\le C X_R^{-1}\big(\|w\|_{\ell^2}^2
                                      +R^2\|\nabla_{\rm lat} w\|_{\ell^2}^2\big).
$$
这里 $\nabla_{\rm lat}$ 用单格差。距小盒 $O(R)$ 的位置上，$|w|+R|\nabla_{\rm lat}w|\lesssim r a_R$，由[分离差分](../../ward/flux/chart.md#结论)对二点取一、二阶并沿 $x$ 到 $y$ 求和。在距小盒 $\asymp l\gg R$ 处，$\chi=1$，上述两项分别至多 $C r R a_l/l,\ C r R^2 a_l/l^2$。由[滑动红外](../../infrared/scale.md) $a_l\lesssim (R/l)a_R$，各二阶和二进求和合计 $O(r^2R^3a_R^2)$。这也保证 $w$ 可直接按 Fourier 二次型配对，故有 (3)。

沿任意 $x/R\to u\in K$，取支在 $u$ 的小邻域、质量一的光滑非负 $f$。其格点和先除以实际总质量归一，因总质量趋一，不改变上面已得的平滑预测极限。由 (3) 在 $a_R^{1/2}$ 单位下把 $z_x$ 换成这只平均窗只付邻域直径的常数倍。令邻域缩至零，在连续端用同一[梯度界](outer-point.md#固定一枚外窗)，得 (2)。

## 两个外区之间的严格差

若磁谱不止一点，则
$$
                      \inf_{u\in K}\big(S_B(u)-S_{B\cup U}(u)\big)>0.
                                                                    \tag{4}
$$
事实上取 $0\le\psi\in C_c^\infty(B)$ 在 $K$ 的一个邻域为一。对支在此邻域的光滑非负单位质量窗 $f$，设 $u_B$ 为盒内逆能量极大点。在[内窗收缩的统一增益](outer-point.md#增益在内窗收缩时不消失)中令 $v$ 为 $U$ 内固定非负非零光滑窗。由
$\langle u_B,\mathcal A\psi\rangle=1$ 及正的分离逆核，有 $-\mathcal E(u_B,v)\ge c>0$。这里 $\mathcal A$ 为逆能量乘子。把 $u_B+t v$ 代入 $q_{B\cup U}(f)$ 并优化，得 $q_{B\cup U}(f)-q_B(f)\ge c'>0$。在各自预测方差中消去相同的 $C(f,f)$ 后才令 $f$ 缩至一点，得 (4)。

## 从出盒质量到弱报告

以下证明即使磁谱只有一点也成立的估计
$$
   \lim_{A\to\infty}\liminf_{R\to\infty}\,
       \inf_{x/R\in K}
       \bigg(\frac{\|\mathbb E[z_x\mid Y]\|_2^2}{a_R}
                                      -S_B(x/R)\bigg)\ge0 .         \tag{5}
$$
空内集的下确界取正无穷。只须对任意 $u\in K$ 和任意 $\delta>0$ 在一个小邻域内取到下界 $-\delta$，所需 $A$ 允许依赖邻域。用有限覆盖和报告精度的单调性便有 (5)。对取样版本以同一批均匀随机数耦合即可。

固定实有号光滑外窗 $p$，在 $u$ 的连续预测值距 $S_B(u)$ 不足 $\delta/8$。以 $B_s$ 表 $B$ 各面向外移 $s$ 的开盒，此段在格点处写 $(B_s)_R$。取 $\kappa>0$ 充分小，使 $\overline{B_{4\kappa}}\subset B'$，且 $p$ 支在 $\overline{B_{4\kappa}}$ 外。取 $u$ 附近半径小于 $\kappa/8$ 的固定非负光滑单位质量窗 $f$，使
$$
                      2C(f,p)-C(p,p)\ge S_B(u)-\delta/4 .
$$
记 $h$ 为 $f_R$ 除以格点总和，$Z_h=\sum h_i z_i$。由[完整盒外预测](outer-local.md)在 $B_{4\kappa}$ 使用 $p$，
$$
      \liminf_R a_R^{-1}
          \big(G(h,h)-G_{(B_{4\kappa})_R}(h,h)\big)
                                              \ge S_B(u)-\delta/4 . \tag{6}
$$

先只在 $T_*=\overline{B_{3\kappa}}\setminus B_\kappa$ 读取报告 $Y_*$。一条从 $h$ 出发而离开 $(B_{4\kappa})_R$ 的普通桥至少到过 $(T_*)_R$ 中 $\kappa R$ 个不同的点。故
$$
       \|\mathbb E[Z_h\mid Y_*]\|_2^2
             \ge (1-e^{-c A\kappa})
                 \big(G(h,h)-G_{(B_{4\kappa})_R}(h,h)\big)           \tag{7}
$$
于 $R$ 充分大成立。确实，[带噪同号预测 (2)](../../continuity/predict-ward.md)对两实色相加，将平均条件协方差上控为普通桥的存活质量。[逐点积分](../../continuity/noisy-path.md#每个走过的点)在每个不同的报告点至多留下因子 $1-c A/R$。取样版本直接用[真角同号预测 (1)](../../continuity/predict-ward.md)，漏掉每处访问的概率为 $1-A/R$。出盒质量至少为 (7) 右边括号内的差，由[留盒比较](../drift/image.md#不损失的方向)。可先在有限自由盒中作比较，对固定格距的有限报告再用[窗口耗尽](../../non-gaussianity/mirror/window.md#穿过窗口与绕开窗口)取极限。

用 Jensen，支撑内至少一处 $i$ 满足 $\|\mathbb E[z_i\mid Y_*]\|_2^2\ge\|\mathbb E[Z_h\mid Y_*]\|_2^2$。当 $|x/R-u|_\infty<\kappa/8$ 时，将整个报告区平移 $x-i$ 后仍在 $T_R$ 中，故平移不变性和增读报告的投影比较给
$$
              \|\mathbb E[z_x\mid Y]\|_2^2
                             \ge\|\mathbb E[Z_h\mid Y_*]\|_2^2 .
$$
缩小这一邻域使 $S_B$ 的变动小于 $\delta/4$，再取固定 $A$ 足够大，由 (6)–(7) 得 (5)。将 (5)、(4) 和 (2) 合用即得 (1)。

若可在某一只盒、内点及所漏一只球上，对每个固定 $A$ 证明弱报告的预测方差不超过右侧线性预测方差加 $o(a_R)$，便排除多质量。每枚 $Y_i$ 的精度虽小，报告数随 $R$ 增长，固定阶磁窗的高斯收敛本身尚不能给出该反向界。
