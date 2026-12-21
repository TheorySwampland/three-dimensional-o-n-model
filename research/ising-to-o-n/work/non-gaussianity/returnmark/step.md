# 在普通上纪录用一座前方盒取得固定损失

**研究推导，待复核。** 三维零场最近邻临界自由 XY。用[任意尺度换端](transfer.md)的记号。假设磁场 Wick 条件 W，允许纯接触协方差子列。设 $s$ 为充分大的二进长度，满足
$$
           X_l/X_s\le C_1(l/s)^{5/6}\qquad(1\le l\le s).           \tag{1}
$$
例如 $X_s/s^{5/6}$ 在二进半径中创上纪录，可用 $C_1=2^{5/6}$。全篇允许把 $5/6$ 换成任意固定 $p>2/3$。由[自动合格 (2)](../ratio/record.md)，固定 $11/4<\rho<3$ 时 $m(s)\asymp s^3 b_s$。若改换 $p$，相应取 $\max(3/2,4-3p/2)<\rho<3$。以下证明只需这一处二荷合格，故也可直接假定它而不用 W。

## 短段的规则和结论

给定[入步以前的旧资料](../height/stop.md)，胞 $C$ 边长 $s$，外端 $u$ 在充分大固定倍数盒之外，该盒内全未动。设 $H_C>0$，按
$$
                  d\mathbb P_C=H_C^{-1}\sum_{b\in C}d\mu_{u b}
$$
及独立新波作实验。取旧高度 $F_0$，$L_C=|\nabla F_0(c_C)|>0$，$e_C=\nabla F_0(c_C)/L_C$。在中心周围最大范数半径 $10s$ 内要求 $\|D^2 F_0\|\le\delta_*|\nabla F_0|/s$，$\delta_*$ 充分小固定。用[独立变换 (1)](../height/normal.md)加一波，长度 $s$，振幅 $\theta>0$ 充分小，得到 $F=F_0\circ\phi$。也允许这一波后接[二进细化](../height/record.md#高度中的二进扰动)，总振幅充分小。此时 $F$ 表示这些变换全部合成后的高度。

固定 $K\ge1,A\ge0$。把 $C$ 分成边长 $r=2^{-k_0}s\ge1$ 的子胞 $D$。停在第一次到达 $c_D+Q_{Kr}$ 的步 $\tau_D$，采用[原来的入盒记录](../height/record.md#实际记录的规则)
$$
     E_D=\{ F(z)\le F(c_D)+A r L_C
             \text{ 对 }\tau_D\text{ 以前全部属于 }Q(C)
                        \text{ 的步列位置 }z\},\qquad
            Q(C)=c_C+[-8s,8s]^3 .
$$
$D(b)$ 表示含真实终点 $b$ 的子胞。存在固定 $\eta_0>0$ 使 $k_0$ 足够大且 $\theta^{-2}2^{-k_0}$ 充分小时，
$$
 \boxed{\quad
  \mathbb P_C(E_{D(b)})\le 1-\eta_0,\qquad
  \mathbb E_C\!\left[\lambda+(1-\lambda)\mathbf1_{E_{D(b)}}\right]
                \le 2^{-c_0}\quad(0\le\lambda\le1/2).
 \quad}                                                            \tag{2}
$$
可取 $c_0=-\log_2(1-\eta_0/2)>0$。$\eta_0,c_0$ 不依赖 $k_0,\theta,K,A$，也不依赖旧记录。$K,A$ 可以影响 $k_0$ 及 $\theta^{-2}2^{-k_0}$ 的门槛。于是可先定损失，再选一段固定长度 $k_0$，例如取 $\theta=k_0^{-2}$。若使用[记录权 (2)](../height/record.md#实际记录的规则)，可取 $\lambda=2^{-a k_0}$ 于 $a k_0\ge1$；对旧资料平均即得新旧层总质量之比至多 $2^{-c_0}$。

## 前方盒上的两个相对矩

由旧法向选一个带号坐标轴 $e$ 使 $e_C\cdot e\ge1/\sqrt3$。只用
$$
                          Y=C+5s e,\qquad Z=T_Y/m(s).
$$
有只依赖合格性和模型的 $c_1,C_2>0$ 使
$$
                  \mathbb E_C Z\ge c_1,\qquad
                      \mathbb E_C Z^2\le C_2 .                     \tag{3}
$$
写 $F_{xy}^J=G_{xy}^J$ 表余图二点，不含外端的半径因子。由[合格壳比较 (3)](../../embedding/association/residence-power.md#结论)，$g_s\asymp X_s/s^3$ 且固定倍率可比。含 $C,Y$ 的固定倍数大胞 $D_C$ 取边长例如 $20s$。按[自由小盒比较 (2)](../speed/arm.md#在入盒后作三角)及[内区平均值下界 (2)](../interior/trial.md#一条相反方向的平均值不等式)，
$$
        \min_{y\in D_C} h_y\gtrsim s^{-3}\sum_{z\in D_C}h_z,
          \qquad \sum_{z\in D_C}h_z\lesssim H_C .
$$
由[平滑相对矩 (1)](../interiorbox/envelope.md)的近端二次矩及 $m(20s)\le20^3m(s)$ 即得 (3) 第二式。

为证第一式，在 $C$ 中取两个边长 $\asymp s$ 的小胞 $U,V$，沿 $e$ 分居中心两侧，各距中面至少 $s/8$。$V$ 在向着 $Y$ 的一侧。记 $H^J_{at}(y)=\langle z_y^2\bar z_a\bar z_t\rangle_J$。先有
$$
             \sum_{a\in U,t\in V,y\in Y}H^J_{at}(y)
                             \gtrsim s^6 g_s m(s).                  \tag{4}
$$
全格上由[合格壳的有限桥三点 (1)](../../embedding/association/harmonic-bridge.md#结论)，每项至少 $c g_s b_s$。为传到完整内盒，沿用[自由内盒保住一次标记](../interior/trial.md#在原图的自由内盒中保住一次标记)，列出允许 $\rho$ 接近三的估计。在全格的自由盒逼近中固定 $a$，取边长 $7s$ 的胞包含 $V,Y$ 且不含 $a$，可使近侧面就在上述中面。由平滑相对矩及全格二点盒和，
$$
         \sum_{t\in V}\int T_Y^2\,d\mu_{a t}
                     \lesssim X_s m(s)^2\lesssim s^3g_s m(s)^2.
$$
由[六面截断](../mirror/window.md#穿过窗口与绕开窗口)及[轴值比较 (6)](../../continuity/prediction.md#逐点的尺度比较)，离开中心周围半径 $Ls$ 盒的桥质量对每对 $a,t$ 在穷竭上极限至多为 $C g_s/L$。故时间一次矩在 $a,t$ 求和后的出盒损失至多 $C s^6 g_s m(s)/\sqrt L$。取固定 $L$ 充分大，删掉盒外边，未出盒路径及其实际时间的密度只增，见[实际时间密度 (3)](../../os/vector/suffix.md#时间密度)和 Ginibre 单调性。余图包含此完整盒，由同一单调性加回其余边即得 (4)。起初所需的完整倍数在这一步选定。

在 $y$ 处用[同号三角式 (3)](../../large-charge/collisionlimit.md#两条格点比较)，
$$
       H^J_{at}(y)h_y
           \le H^J_{au}(y) F^J_{yt}+H^J_{tu}(y) F^J_{ya},
$$
其中所有含 $u$ 的读数都乘上其剩余半径。左侧在 (4) 的区域上求和至少为 $c s^3 H_C g_s m(s)$。右侧因 $F^J_{yt},F^J_{ya}\lesssim g_s$ 及[单次标记公式](../clock/active.md#截止到任一前缀)，求和至多
$$
                  C s^3 g_s\sum_{b\in C}\int T_Y\,d\mu_{u b}.
$$
约去共同因子得到 (3) 第一式。这一步只需经终点后验求和的下界。

## 一波计数

对每个 $b\in C$ 及 $y\in Y$，
$$
              e_C\cdot(y-b)\ge(5/\sqrt3-\sqrt3)s,\qquad
                       |y-b|_2\le7s .
$$
$Y$ 距 $Q(C)$ 边界大于 $s$。在 $E_D$ 上它的一个固定正比例邻域在 $\tau_D$ 时全未动，因高度梯度距 $L_C e_C$ 至多 $C\delta_* L_C$ 加上总振幅的常数倍乘 $L_C$，而 $Kr/s$ 和 $Ar/s$ 已充分小。

固定全部新波，按[停后换端 (1)](transfer.md#停止以后按小胞换端)的证明在 $\tau_D$ 停止。以 $d=s$ 将 $Y$ 分成小胞，得
$$
     \sum_{b\in D}\int\mathbf1_{E_D} Z\,d\mu_{u b}
               \lesssim (r/s)^3
                       \sum_{b'\in D_C}\int\mathbf1_{E_D}\,d\mu_{u b'} .
$$
右边 $E_D$ 要求到过该放大胞，仍用旧的 $D$。对右边固定 $b'$ 和完整新桥，按这条桥首次入步的次序排列旧胞。给定其余波，只平均长度 $s$ 的那一波。由[入步计数 (1)](../sectorstep/angle.md)或[换端后的计数](transfer.md#给定新桥后数旧终点)，合格胞数的条件期望至多 $C_{K,A}\theta^{-2}(s/r)^2$。因此
$$
               \mathbb E_C[\mathbf1_{E_{D(b)}} Z]
                       \lesssim_{K,A}\theta^{-2}2^{-k_0}.
$$
把右侧取到 $c_1/2$ 以下。由 (3) 及 Cauchy–Schwarz，
$\mathbb P_C(E_{D(b)}^c)\ge c_1^2/(4C_2)$，取此数为 $\eta_0$ 得 (2)。这里没有使用此前任一主层的增长、到达率或连续时间极限。
