# 磁盒和平台、刚度消失和任意自然强度纵场中的净流

**研究推导，待复核。** 临界三维最近邻自由 XY，只假设[标准柱曲率](../../../ising-to-o-n/work/os/vector/twist.md)一致有界。取任一格点尺度列 $s\to\infty$，
$$
   X_r=\sum_{x\in Q_r}\langle s_0\cdot s_x\rangle_0,\quad
         a_s=\sqrt{X_s/s^3},\quad h=H_s=1/(s^3 a_s).
$$
$Q_r$ 是最大范数盒，半径可向下取整。设 $A_s(F)$ 是固定紧支光滑向量窗 $F$ 缩至普通边的表，$A_{s,i}(x)=s^{-1}F_i((x+e_i/2)/s)$。也可用精确线积分。记
$$
     \mathcal M_u(A)=E_u e^{A\cdot I}
$$
为第一轴场 $u$ 的无偏移整数流母函数，$V_u$ 为方差。先取全格自由极限。

[已有的周期化学势结论](../../../ising-to-o-n/work/lee/plateau.md)给出平台列上一个常量时间扭角的周期配分分解及 $s\rho(H_s)\to0$。[磁场的簇分解](../../../ising-to-o-n/work/os/disintegration.md)允许独立磁白噪声，[联合磁接触](../insertion/contact.md#单独一对磁标签)另有混合矩近对因子化。本页使用全格自由态，给出**任意非齐次**自然剂量正背景下所有光滑净流测试的不变性，也把全格刚度条件反过来使用。

## 等价的退化情形

以下关于同一列的命题等价。

* 任一固定 $b>0$ 有 $X_{b s}/X_s\to1$。
* 缩放刚度 $s\rho(H_s)\to0$。
* 任一紧支光滑实窗 $F$，$V_{H_s}(A_s(F))-V_0(A_s(F))\to0$。
* 任一固定 $C<\infty$，对任意非齐次表 $0\le u_x\le C H_s$ 一致有
  $$
         \mathcal M_u(A_s(F))-\mathcal M_0(A_s(F))\to0               \tag{1}
  $$
  对固定有限张测试的复线性组合在系数紧集上一致。
* 在零场配分中加入紧支磁窗
  $$
          h\sum_x [f(x/s)\cos\theta_x+g(x/s)\sin\theta_x]
  $$
  和普通边的偏移 $-\mathrm i A_s(F)$。记除以原配分的比为 $\mathcal Z_s(f,g,F)$。则
  $$
     \boxed{\quad
       \mathcal Z_s(f,g,F)
             =\mathcal M_0(A_s(F))\exp\!\left(\tfrac14\int(f^2+g^2)\right)
                                                          +o(1).
            \quad}                                                   \tag{2}
  $$
  误差仍对任意固定有限组光滑紧支窗的复系数在紧集上一致。

因而如果实际刚度在磁盒尺度上退化，普通磁场就只剩独立于净流的两份白噪声，单色强度 $1/2$。还沿原列有
$$
       \frac{\chi(t H_s)}{X_s}\to\frac12,\quad
         s^3 p(t H_s)\to \frac{t^2}4,\quad
         s\,m_T(t H_s)\to0\qquad(t>0)                              \tag{3}
$$
对每一固定 $t$ 成立。$\chi=M/h$ 是相应正场下的横色磁化率，$p$ 为齐次磁增压，$m_T$ 为全格横色真指数质量。尚未判定临界模型是否确有这种退化列。命题也不给非退化列上 $s m_T$ 的正常数下界。

## 盒和、磁化与二次型

若第二项成立，任一 $0<b<1$ 都有 $X_{b s}/X_s\to1$，否则[两处尺度的刚度下界](helical.md#两处尺度的结论)在一条子列给出矛盾。由[轴向位置比较](../../../ising-to-o-n/work/infrared/scale.md#自由态与两个方向的反射)，$G(s e_1)$ 乘 $s^3$ 至多为 $C[X_s-X_{s/16}]$，其中 $G$ 是零场点积。确实保留一范数不超过 $s$ 且最大范数至少 $s/8$ 的一片。半径 $b s$、$b>1$ 时，外侧各点均由该轴向值上盖，得第一项。

反之设第一项成立。在 $t h$ 的齐次场，由[状态方程](helical.md#一处尺度给两个全域上界)，$M(th)\le C_t a_s$。由[横色核夹逼](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md#记号与抽路)及[位移尾 (5)](../../../ising-to-o-n/work/xy-cft/screen/equation.md#内点与横向尾)，
$$
     G(x)-M(th)^2\le 2K_{th}(x)\le G(x),\qquad
     \sum_{|x|\ge A s}K_{th}(x)\le C_t X_s/A^3 .
$$
分别用 $\delta s$ 内的下界与 $A s$ 内的上界，先送尺度再送 $\delta\downarrow0,A\to\infty$，即得 (3) 首式。积分给出磁增压结论，因 $0\le s^3h M(th)\le C_T$ 对 $t\in[0,T]$ 成立。再估 $s(th)^2\sum |x|^2K_{th}(x)$，内段 $|x|\le\delta s$ 至多 $C_t\delta^2$，外段 $|x|\ge A s$ 至多 $C/A$，中间段由盒和比趋于零。故 $s\rho(th)\to0$，特别有第二项。

标准柱界下，零场齐次化学势增压 $g_0(v)\ge c|v|^3$ 于小 $v$ 成立，见[接线及一荷柱隙](../../../ising-to-o-n/work/lee/series.md#化学势压强与横向质量)。(3) 最后一项由[正场屏蔽 (3)](../../../ising-to-o-n/work/lee/stiffness.md#正场刚度)在 $v=m_T(th)/2$ 使用 $g_0(v)\le C v^2\rho(th)$ 即得，该处 $v\to0$ 也由所引一荷柱隙页的质量上界成立。

若第三项成立而 $s\rho(h)$ 沿部分列有正下界，则[齐次线性谱界](../../../ising-to-o-n/work/xy-cft/smoothing/symbol.md#任意场强的点态上界)在固定小的 $|p|\le c$ 上给出
$$
              s[\widehat L_h(p/s)-\widehat L_0(p/s)]\succeq c'I .
$$
所有频率上左侧均半正定。取积分非零的紧支窗，按 Parseval 保留这块频率球即矛盾。第四项蕴含第三项只需在复参数原点取二阶导数。第五项蕴含第一项则只需取 $F=0$ 的两枚分离磁窗。若 $X_s-X_{b s}$ 对某个 $b<1$ 不可略，覆盖 $\{b\le|x|_\infty\le1\}$ 的固定有限个小球，可选其一有正比例质量。用一对严格分离的非负同色测试，使其卷积在该球有正下界，得到不趋零的分离协方差，与 (2) 矛盾。大于一的倍率同样由轴向比较补全。

## 所有自然强度纵场的长开路

以下从第一项证明余下两项。取 $u$ 如 (1)，在任一足够大的有限自由盒中用[场端开路的计数测度](../../../ising-to-o-n/work/xy-cft/smoothing/traverse.md) $\mu_u$。令 $Q$ 为含测试支撑的半径 $C_F s$ 盒。对任意固定 $\delta>0$，
$$
      \sup_{u}\mu_u\{\gamma\text{ 碰到 }Q,\
                               \operatorname{diam}\gamma\ge\delta s\}\to0 .
                                                                    \tag{4}
$$
证明分三步，不要求 $u$ 有紧支。

* 两端均在 $Q_{R s}$ 外时，$R\gg C_F$。逐路撤掉该大盒中的纵场，余下场路的质量只升。用[缩点触及 (1)](../../../ising-to-o-n/work/xy-cft/arm/wire.md#记号与结论)及[小接线](../../../ising-to-o-n/work/xy-cft/smoothing/pin.md)，对触到 $Q$ 而言上界为 $C_F' R^{-2\theta}$，$\theta>1/2$。一端在 $Q_{R s}$ 中而另一端在 $Q_{A s}$ 外，$A\gg R$，两组之间全部开路的权至多为相应端权。撤去其余场、增两端至硬钉后至多为 $C (R/A)^\theta$。
* 于是只看两端都在 $Q_{A s}$ 内。若相距至少 $\epsilon s$，$\epsilon>0$ 固定，全部这类路径总质量由 $2K_u\le G$ 至多为 $C_A h^2 s^3 [X_{3As}-X_{\epsilon s/2}]=o(1)$。这里 $\epsilon$ 取最大范数间距。
* 若两端相距小于 $\epsilon s$，将起点放入边长 $\epsilon s$ 的分块，终点在其三倍块。只留三倍块的场，按逐路撤场仍为上界。$\epsilon\ll\delta$ 时路径必出以块心为心的 $\delta s/4$ 盒。在盒外点组成的目标上用[缩点触及](../../../ising-to-o-n/work/xy-cft/arm/wire.md#记号与结论)，本块的计数至多为相对曲率的平方。该曲率不超过三倍块场强之和乘那份全钉外沿引起的最大磁化，因 $K$ 随场下降及 Ward。由[柱界下的一臂磁化](../../../ising-to-o-n/work/xy-cft/smoothing/scale.md#两次使用小接线)至多 $C_\delta h(\epsilon s)^3 a_s=C_\delta\epsilon^3$。所有 $O_A(\epsilon^{-3})$ 个块的代价至多 $C_{\delta,A}\epsilon^3$。

小盒及距离取整只影响常数。先送 $s$，再令 $\epsilon\downarrow0$，最后取 $R,A/R$ 足够大，得 (4)。同一计数还说明，直径小于 $s$ 且碰到 $Q$ 的开路质量至多为常数。此时两端均在 $Q$ 的 $s$ 邻域，直接用 $C h^2s^3 X_{C's}\le C''$。

## 开路归零与全部净流源

对任一固定实测试 $A=A_s(F)$，有
$$
                         \int A_\gamma^2\,d\mu_u\to0 .             \tag{5}
$$
对直径至少 $\delta s$ 的开路，按[有场平滑净流](../../../ising-to-o-n/work/xy-cft/smoothing/bias.md)有
$$
                     \int(\cosh(t A_\gamma)-1)\,d\mu_u\le C_{t,F}
$$
对任意固定 $t$ 一致。由 (4) 及 Cauchy，得长路部分趋零。直径小于 $\delta s$ 的路按碰到的第一个 $\delta s$ 小盒分组，取任意固定小盒次序。每个盒把测试乘上尺度 $\delta s$ 的截断，使同组的整条路径积分保持不变。所得表是 $C_F\delta$ 乘一枚尺度 $O(\delta s)$ 的标准测试。对新测试用同一有场上界，此时 $u\le C H_s\le C H_{\lceil C'\delta s\rceil}$。于是所有短路的 $2p$ 次积分之和至多 $C_p\delta^{2p-3}$。由总质量有界及 Hölder，送 $\delta\downarrow0$ 即得 (5)。

在实净流偏移下，抽出所有场开路用[全部开路的余振幅表示 (5)](vortex.md#短段内提取全部开路)，将显式余弦换成双曲余弦。余图是无场的削弱图，实净流增压由无缩幅零场值上盖。增场给另一方向，故
$$
         1\le\frac{\mathcal M_u(A)}{\mathcal M_0(A)}
                     \le E_u\prod_{\gamma\ {\rm 开路}}\cosh A_\gamma .
$$
右式乘积的对数介于零与 $\sum_\gamma A_\gamma^2/2$ 之间，按 (5) 趋零依概率。其二阶矩由整份开闭路 $\cosh(2A_\gamma)$ 的乘积均值上盖，即 $\mathcal M_u(2A)\le C_F$，故右端趋一。固定测试后可送自由耗尽。用复测试的实部控制模及正规族，证明 (1)。

## 实际磁窗

先只加第一轴场 $u_x=h b(x/s)$，$b$ 为非负 Lipschitz 紧支。以 $Z(u)$ 记相对零场的磁配分比。对 $0\le t\le1$，由 Ward、
$2K_{tu}(x,y)\le G(x-y)$ 及齐次场磁化 $O(a_s)$，有
$$
   \frac{d}{dt}\log Z(tu)=t K_{tu}(u,u),\qquad
        0\le G(x-y)-2K_{tu}(x,y)\le C a_s^2 .
$$
后一不等式见[带场点积夹逼](../../../ising-to-o-n/work/xy-cft/arm/vacuum.md#记号与抽路)，先在全格用 Ginibre。距离超过 $\delta s$ 的点对在 $G(u,u)$ 中总贡献趋零，距离不超过时换核代价至多 $C h^2 s^3(\delta s)^3 a_s^2\le C'\delta^3$。由第一项及 Riemann 和 $G(u,u)\to\int b^2$。故 $\log Z(u)\to\frac14\int b^2$。

若 $f,g$ 非负实光滑，取 $b=|f+\mathrm i g|$，角度 $\phi=\arg(f+\mathrm i g)\in[0,\pi/2]$，在 $b=0$ 随便取此范围内的角。把磁端相位搬到普通边，
$$
           \mathcal Z_s(f,g,F)= Z(u)\,
                   E_u e^{(A+\mathrm i\nabla\phi)\cdot I} .
$$
对给定支撑上的磁端，
$$
     V_u(\nabla\phi)=
           \tfrac12\sum_{x,y} u_x u_y K_u(x,y)(\phi_x-\phi_y)^2
                                      \longrightarrow0 .
$$
确实只需对两端都在支撑内求和，$b_x b_y(\phi_x-\phi_y)^2$ 由 $C(|f_x-f_y|^2+|g_x-g_y|^2)$ 控制。近对角用光滑性，远处用盒和平台。因 $\mathcal M_u(2A)$ 有界，Cauchy 及 (1) 给出 (2) 在这组实测试上成立。复参数联合局部有界可在角 Fourier 展开逐项取模，每枚磁端的正负向系数都由固定紧支非负光滑窗乘 $Ch$ 上盖，净流偏移换为其实部，使用上面的 $Z$ 估计及有场平滑净流上界。任意实测试可写成两枚非负光滑测试之差，故正规族及唯一性给出 (2) 的全部断言。
