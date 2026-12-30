# 周期方柱的零动量和两枚真空导数

**研究推导，待复核。** 取[常数定标](unit.md)的 W 和上游。第三方向为时间。横截面为普通方环面 $\Lambda=(\mathbb Z/W\mathbb Z)^2$，无时间错缝，时间无限。$W$ 在本页公式中表横向格步数。取原临界耦合，时间取平稳真空。写 $P$ 为整数层一步正转移除以首值，$\Omega$ 为正单位首向量，$\mathcal H=-\log P$。以下均是单层乘子及有限横截面的算子。

取 $X=J,F_{12}$ 之一，$Y=S_m$ 为[同型星形](star.md)，$m$ 充分大而固定，故 $L_Y>0$。记
$$
     Q_Z=\sum_{x\in\Lambda} Z(x),\qquad
     C_{ZU}(n)=W^{-2}\langle Q_Z\Omega,P^nQ_U\Omega\rangle,\qquad
     c=L_X/L_Y.
$$
$Z,U$ 可取 $X,Y$ 及其线性组合。由于平移及正方形对称，$Q_Z\Omega$ 位于横向零动量，正交于真空。

存在与 $W$ 无关的 $0<a<b<\infty$ 和 $\eta,c_0>0$。写
$$
                    E_W=\mathbf1_{[a/W,b/W]}(\mathcal H).
$$
则
$$
 \boxed{\begin{aligned}
      \|E_W Q_Y\Omega\|&\asymp W^{-1},\\
      \|E_W (Q_X-cQ_Y)\Omega\|&\le C W^{-1-\eta},\\
      \frac{C_{XY}(n)}{C_{YY}(n)}&=c+O_\delta(W^{-\eta/2})
      \quad\big(\delta W\le n\le c_0 W\log W,\ \delta>0\big).
 \end{aligned}}                                                      \tag{1}
$$
因此该型一圈的正号可在**同一有限横截面**比较两种齐次耦合的真空导数。对每个 $Z$ 让层内 Boltzmann 权乘 $e^{t Q_Z}$，竖键不动，以 $\dot\Omega_Z$ 记正单位首向量对实 $t$ 的零点导数。则
$$
 \boxed{\qquad \|E_W\dot\Omega_Y\|\asymp 1,\qquad
          E_W\dot\Omega_X=c E_W\dot\Omega_Y+O_{\rm norm}(W^{-\eta}).
             \qquad}                                                 \tag{2}
$$
可只取二幂 $W$。此时带内维数还有一致上界。因此选带内使 $|\langle v,\dot\Omega_Y\rangle|$ 最大的一枚实单位能量本征向量 $v$，取正的符号，必有
$$
      \langle v,\dot\Omega_Y\rangle\asymp1,\qquad
      \langle v,\dot\Omega_X\rangle/
            \langle v,\dot\Omega_Y\rangle=c+O(W^{-\eta}) .          \tag{3}
$$
若有简并，在整个本征空间上选择。仍须证明 (2) 两向量在此带有严格正的内积下界，或在 (3) 中取得相应的正下界。没有声称最低一枚非真空态就能测试符号。

## 内盒半径与轴距

记全格期望为 $\omega$，方柱期望为 $\omega_W$。允许横向有绕环，只在比较时留出原格嵌入盒。若 $D$ 为两点最大模距离，时间差不取模，横向取最短代表，则
$$
      |\omega_W[Z(0)U(y)]|\le C(1+\min(D,W))^{-6} .                 \tag{4}
$$
若其中一枚为 $X-cY$，则再多付 $(1+\min(D,W))^{-\eta}$，两枚都换则付两次。这由[有号消元](unit.md#对相对误差求和)和[零场铁磁续接 (1)](../xy-cft/screen/period.md)在两个互离的固定小比例盒应用。各个固定小 $D$ 由有界性处理。

若 $D\le c_*W$，$c_*>0$ 充分小，则有额外的全格比较
$$
      |(\omega_W-\omega)[Z(0)U(y)]|
                \le C (1+D)^{-6}((1+D)/W)^\rho,\qquad 1<\rho< 3 .
                                                                    \tag{5}
$$
这里 $\rho$ 可取[热键相对幂 (3)](../xy-cft/temperature/unit.md#全轴相对幂)的 $d_1$。先设 $D$ 足够大。将乘积减去全格均值作一个 $Q_{r/2}$ 读数，$r\asymp D$ 充分大。在自由 $Q_{4r}$ 内，按 $Q_r$ 壁取符号测试，再把两槽各自预测到固定小比例 $D$ 的内盒，按[同一续接估计](../xy-cft/screen/period.md)，得此中心化读数 $m_r\le C D^{-6}$。用[单态模板的热方向 (2)](../xy-cft/temperature/template.md#结论)至 $l=\lfloor W/20\rfloor$，再用该半径的嵌入盒估计方柱均值，即得 (5)。有界距离将 $r$ 取固定起点。由此证明可见，只要总读数的内盒保留，(5) 对其外任意有限零场非负耦合续接亦成立。这里没有更换柱内的未扰动模型。

## 横向零动量保留正质量

当 $n\to\infty$ 且 $n\le c_* W/2$，
$$
 \boxed{\qquad
      n^4 C_{ZU}(n)=\frac{\pi}{4} (A:A)C_T L_Z L_U
                           +o_n(1)+O((n/W)^\rho).
      \qquad}                                                       \tag{6}
$$
确实用平移不变性消掉一个横向求和。$D\le c_* W$ 内，(5) 的误差以横向二幂环求和是 $O(n^{-4}(n/W)^\rho)$。其余方柱与全格尾由 (4) 及对应的全格幂界各至多 $C W^{-4}$。全格和用[全部分离核](unit.md)与同一可积上盖变成标准二点平面积分。

核对积分。设 $x=(y,1)$，$y\in\mathbb R^2$，$r=|y|$，$e=x/|x|$。两种 $A$ 都只在前两维非零且无迹。反演矩阵为 $I_e=I-2ee^t$，则
$$
 A:I_e A I_e=A:A-4|Ae|^2+4(e^tAe)^2 .
$$
最后两项中，$|Ae|^2=(A:A)r^2/(2(1+r^2))$，$(e^tAe)^2$ 的圆周平均为 $(A:A)r^4/(4(1+r^2)^2)$。故连同二点的 $|x|^{-6}$ 后，圆周平均正好是 $(A:A)(1+r^2)^{-5}$。再用 $2\pi\int_0^\infty r(1+r^2)^{-5}dr=\pi/4$，得到 (6)。这里积分没有因应力守恒而消失。

## 固定能带

对正测度 $\mu_W(dE)=W^{-2}\|P_{\mathcal H}(dE)Q_Y\Omega\|^2$，$C_{YY}(n)$ 是其 Laplace 变换。取固定的充分小 $\epsilon>0$，令 $t=\lfloor\epsilon W\rfloor$。由 (6) 在 $\lfloor t/2\rfloor,t,2t$ 处的比较，
$$
           C_{YY}(t)-C_{YY}(2t)\ge c_1 W^{-4},\qquad
           C_{YY}(\lfloor t/2\rfloor)\le C_1 W^{-4}.
$$
前一差中，$E<a/W$ 的代价至多 $a\epsilon C_{YY}(t)$，$E>b/W$ 的代价至多 $e^{-b\epsilon/3}C_{YY}(\lfloor t/2\rfloor)$。依次取 $a$ 小、$b$ 大，得到
$$
        \mu_W([a/W,b/W])\asymp W^{-4},\qquad
        C_{YY}(n)\ge c_2 W^{-4} e^{-bn/W}.                           \tag{7}
$$
这里上界用 $e^{bt/W} C_{YY}(t)$ 即可。由 (4)，$C_{X-cY,X-cY}(n)\le C_\delta W^{-4-2\eta}$ 于 $n\ge\delta W$。先取 $n=t$ 用来投影，再对任意该范围内的 $n$ 用 Cauchy–Schwarz 及 (7)，得到 (1)，可取 $c_0=\eta/b$。无需假定有限体积的标度极限。

在二幂横宽，按[周期柱热迹](../embedding/cover.md#纯虚偏移的同号双盖与立方绕数)及标准柱曲率的上界，$\operatorname{Tr} P^W\le C$。因而 $\dim E_W\le e^b C$。也可在[两种周期的热迹 (3)](../ising-iii/cone.md#正交与对角周期的热迹)的证明中直接使用有界柱曲率。

## 两种层内耦合

在 $L^2$ 的积 Haar 实现上，变更后的未归一转移为 $e^{t Q_Z/2} T e^{t Q_Z/2}$。有限截面上 $Q_Z$ 有界，正的紧转移首值孤立单重，实参数微分存在。其首值的对数导数为零，因真空均值为零。微分本征方程并投到上述带，
$$
           E_W\dot\Omega_Z=
                \frac{1+P}{2(1-P)} E_W Q_Z\Omega .                   \tag{8}
$$
乘子在带内两侧均与 $W$ 同阶，给出 (2)。由有限维上界及正交分解得 (3)，可以在实际横向零动量及对应正方形反射字符内选择。$Q_J$ 正好是两个方向的真最近邻键总和之差，$Q_{F_{12}}$ 正好是两种面对角键的总和之差。$Q_{S_m}$ 只把对应长度换为 $m$ 倍并带上[星形因子](star.md#最近邻的精确关系)。允许对原先没有的边作带号的零点微分，未使用改动后的反射对称。
