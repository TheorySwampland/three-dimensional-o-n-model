# 维数三标量插入的首根检测

**条件定理，研究推导待复核。** 取[有限径向谱带](band.md)中的非高斯共形磁场子列，$1/2<\Delta<1$。以下直接处理 [Huang 更正版第 40 章](https://hexagonmath.org/2612.02399v2)中减去一份参照二点的变分。只用一个基场，不需将形式切向量积分成一簇真实共形场，也不假设近邻根不会分裂。

令 $\phi^1,\phi^2$ 为实磁场，二点 $\delta_{ij}|x-y|^{-2\Delta}$，$Z=(\phi^1+\mathrm i\phi^2)/\sqrt2$。取维数三、内部 $O(2)$ 不变的实标量初级态 $A$，记对应点插入为 $A(z)$。取非负双源 $C=(f,g)$，$V_C=Z(f)+\bar Z(g)$，$F=\exp(t V_C)$，$t^2=w$。对 $Y=(0,e_1)$ 记
$$
 I_\epsilon(Y)=\int_{\min(|z|,|z-e_1|)>\epsilon}
       \langle A(z)\phi^1(0)\phi^1(e_1)\rangle\,dz .
$$
令 $F_{>u,z}$ 将两个窗都乘上 $\mathbf1_{\{|x-z|>u\}}$。下式存在，给 $w$ 的整函数
$$
       \dot H_C(w)=\lim_{\epsilon\downarrow0}
         \left[\int_{\mathbb R^3}\langle A(z)F_{>\epsilon,z}\rangle dz
               -\frac{I_\epsilon(Y)}2\,t\partial_t H_C(w)\right].
                                                                    \tag{1}
$$
在共同的磁单位下，若[一个主窗附近的首根簇重心斜率](grading.md#条件和记号)全零，则 $A$ 给出的全部参照二点扣除后的磁矩变分为零。结论针对**响应**，并未由此断言 $A=0$，也还未把 XY 的格距差商识别为 (1)。

## 单磁腿附近

径向态 $A$ 的点插入用[任意精度的准备](band.md#带任意精度的准备)取得，在球心缩小。它有标量初级的点变换律。具体地，带缓冲的局部 Möbius 作用可在径向态上按[共形生成元](../stress/radial.md#两个任意径向态的分离配对)展开。固定中心后，特殊共形生成元杀掉 $A$，只剩旋转和伸缩。移至任意中心后即可使用点变换律。内部对称和三点共形协变给
$$
   \langle A(z)\phi^i(x)\phi^j(y)\rangle
       =\lambda\delta_{ij}
          \frac{|x-y|^{3-2\Delta}}{|z-x|^3|z-y|^3}.
                                                                    \tag{2}
$$
令 $\omega_2=4\pi$，故 $I_\epsilon(Y)=2\omega_2\lambda\log(1/\epsilon)+c_A+o(1)$，因为两处奇点减去本身的径向主项后绝对可积。对任意另一参照对，按比例换元并扣掉二点倍数即得
$$
                 \dot\Delta=-\omega_2\lambda .                       \tag{3}
$$

在下面的局部估计里 $z$ 位于某个固定球内，待准备的词都位于更大球的内部并与反射面保持正距。对 $d=|x-z|$，记
$$
          W_i(z,x)=A(z)\phi^i(x)-\lambda d^{-3}\phi^i(z).
$$
由 (2)，将 $z$ 化为零、$d$ 化为一之后，此词在实磁层上的投影为零，且本身为奇。它具有[谱带逼近 (1)](band.md#带任意精度的准备)，因为单位间距的两个有限能态的乘积也有此性质。取某个 $0<\eta<\min(1,3-2\Delta)$，充分小使余下奇谱不低于 $\Delta+\eta$。若普通 $G$ 只读 $B_l(z)$ 外部，且 $d\le l/4$，则在上述更大球准备时
$$
 \begin{split}
      \|[W_i(z,x)G]\|_{\rm rad}
          &\le C d^{-3-\Delta}(d/l)^{\Delta+\eta}\|G\|_p,\\
      \|[A(z)G]\|_{\rm rad}
          &\le C l^{-3}\|G\|_p ,
 \end{split}                                                        \tag{4}
$$
$p$ 为充分大的固定有限数。首式将单位间距的词准备到半径二的球，再用[带外测的谱余项 (7)](band.md#外测存在时仍可截断谱)传播到半径 $l$。第二式用同文 (3)。这些估计对缩小的球仍一致。若只取真空配对，外测也可直接用其球外反射范数。

## 指数窗和孔的极限

写 $V_C=\sum_j\int v_j(x)\phi^j(x)\,dx$，$v_j$ 可为复数。在 $z$ 的半径 $d,2d$ 之间记指数的线性部分为 $X_d$。配对界给
$$
          \|X_d\|_p\le C_p d^{3-\Delta},\quad
          \|F_{>d,z}-F_{>2d,z}-X_d F_{>2d,z}\|_p
                         \le C_p d^{6-2\Delta}
$$
对固定振幅紧集一致，窗截断可用普通矩逼近。在线性项中将 $F_{>2d,z}$ 换为 $F_{>8d,z}$ 仅需同一二阶费用。由 (4) 第二行，插入 $A(z)$ 后这些误差的准备范数合计 $O(d^{3-2\Delta})$。

对留下的线性项，先取 $W_i(z,x)$ 部分。把 $F_{>8d,z}$ 望远镜展开至固定的大半径，使末项为一。每层 $l$ 到 $2l$ 的差是 $B_l(z)$ 外部读数，普通 $p$ 阶范数至多 $C l^{3-\Delta}$，末项代价为常数。由 (4) 第一行，连同 $x$ 的壳体积，费用至多
$$
          C d^\eta\left(1+\sum_{8d\le l\le C_0}^{\rm dyadic}
                                      l^{3-2\Delta-\eta}\right)
                    \le C' d^\eta .                                 \tag{5}
$$
对超过固定小半径的部分可直接用该固定半径作最后一次传播。这里必须逐层加入外窗，直接用 $d$ 邻域的总误差会损失奇谱增益。

若 $\lambda=0$，(5) 已使 $[A(z)F_{>\epsilon,z}]$ 在大球准备范数中有极限，误差 $O(\epsilon^\eta)$，在 $z$ 的紧集及振幅紧集上一致。任意一段内半径比至多二的末壳有同一界。还允许用一枚固定磁点替代 $F$，但在磁点附近要按 $|x-z|^{-3+\eta}$ 计费，由 (4) 第一行即得，仍局部可积。

若 $\lambda\ne0$，为证明 (1) 只需标量期望。剩余的单腿主项为
$$
     \lambda t\sum_i\int_{d<|x-z|<2d}|x-z|^{-3}v_i(x)
                          \langle\phi^i(z)F_{>8d,z}\rangle dx .
$$
由 Wick 界，恢复删去的窗后带点期望的误差至多 $C d^{3-2\Delta}$。点与删去部分直接配对时积分 $|x-z|^{-2\Delta}$，否则删去的腿与其它窗配对，费用至多 $C d^3$。将 $v_i(x)$ 换成 $v_i(z)$ 另付 $O(d)$。于是每壳的主项是
$$
        \omega_2\lambda\log 2\;t
                    \sum_i v_i(z)\langle\phi^i(z) F\rangle ,
$$
末壳改用相应半径比的对数。对 $z$ 积分恰好给出 (1) 的对数减项。远端 $|z|\to\infty$ 的积分由 $O(|z|^{-6})$ 控制，可将一个远离窗支撑的固定点取作反演中心，反演后 $A$ 仍与整个窗有固定间距。故 (1) 收敛。所有这些估计对有限个光滑源的复振幅紧集一致，故所给函数为整函数，且各阶可逐项提取。其值为偶函数，由内部反号。

## 冻结伸缩指数

取 $C_b(x)=b^3 C(bx)$。在 (1) 中换元，孔的半径变为 $b\epsilon$，参照项变化为
$$
       (I_{b\epsilon}(Y)-I_\epsilon(Y))/2
                           \longrightarrow-\omega_2\lambda\log b .
$$
故
$$
         \dot H_{C_b}(w)
            =\dot H_C(b^{2\Delta}w)
               +2\dot\Delta\log b\,(E H_C)(b^{2\Delta}w),
                      \qquad E=w\partial_w .
$$
因此首根重心的斜率在主窗及其近一倍率上为零，就有 $\dot\Delta=0$，从 (3) 得 $\lambda=0$。以下只在该情形工作，参照扣除已消失。

说明此时磁矩的变分没有隐藏接触项。固定有限枚互异磁点 $x_i$，在 $z$ 附近按最近、次近半径 $d\le l$ 分类，上限取一。对于落在半径 $\delta$ 球外的其余磁点，要求 $r_i=|x_i-z|\ge 2\delta$。其球外反射范数受以下量控制，$\pi$ 为任一部分配对，
$$
        C_n\sum_\pi
          \prod_{\{i,j\}\in\pi}|x_i-x_j|^{-2\Delta}
          \prod_{i\ {\rm 未配}} r_i^{-\Delta}.                        \tag{6}
$$
事实上反射平方中同侧的配对均付通常二点，跨球边至多付 $C(\delta/(r_i r_j))^{2\Delta}\le C(r_i r_j)^{-\Delta}$，再对两侧部分配对的乘积开根号并取算术平均。若各点限在 $r_i\le u_i$，每一项的积分至多为 $C_n\prod u_i^{3-\Delta}$。配对项直接分较小和较大球上下积分，未配项单独积分。

若最近两腿可比，用 $\delta=d/2$ 和 $A$ 的范数 $O(d^{-3})$，两点都在 $O(d)$ 内，(6) 后的积分费用 $O(d^{3-2\Delta})$。若 $d\le l/8$，把最近腿与 $A$ 放在半径 $l/2$ 的球内，用 (4) 第一行的内态估计，余下点用 (6)，得 $O(d^\eta l^{3-2\Delta-\eta})$。若只有一枚近点，$l=1$ 即可。故各固定阶在所有碰撞区域绝对可积。同一结论适用于带一枚分离点腿的响应，靠近该点用 (4)。先去掉孔再积分给 (1) 的系数，且由 $A$ 的维数三初级律，积分与反演相容。特别是
$$
         \dot T_C^\pm=\dot Q_{C^I}^\pm(0)
$$
可由带点公式直接定义，无须另求无穷远导数。

## 长球带的两端同时减项

取 $F=e^{tV_C}$ 在单位球内、$J=e^{tV_B}$ 在球外，支撑分别严格分开并避开零和无穷远。记 $F_r=\mathscr D_r F$，$m_i(0)=\phi^i(0)$，$m_i(\infty)$ 为反演腿，
$$
  p_i=\langle F m_i(\infty)\rangle,\qquad
  q_i=\langle m_i(0) J\rangle,\qquad
  F_r^*=F_r-\langle F\rangle-r^\Delta\sum_i p_i m_i(0),\qquad
  J^*=J-\langle J\rangle-\sum_i q_i m_i(\infty).
$$
由于 $\lambda=0$，展开乘积得
$$
 \begin{aligned}
 &\partial_\theta\big(
         \langle F_r J\rangle-\langle F\rangle\langle J\rangle
                   -r^\Delta\sum_i p_i q_i\big)\\
 &\hspace{24mm}=
                \int_{\mathbb R^3}\langle A(z) F_r^* J^*\rangle\,dz .
 \end{aligned}                                                       \tag{7}
$$
式中左侧只用 (1) 的线性变分及其带点版。两枚磁腿和 $A$ 的项由 (2) 为零，一枚腿的项由反号为零。积分中两端的 $p_i,q_i$ 均为原值，展开后已经生成了左侧对各自另一端的微分。

取足够大的固定 $M$。在 $|z|\le Mr$，先按 $r$ 作单位。$A$ 的权与体积抵消，$F_r^*$ 回到固定内词。由 (5) 及单腿估计，$A(z)$ 与这个内词在固定大球中的准备范数可积，一致独立于 $r$。外端反射态已去掉真空和最低磁层，传播至该球后范数为 $O(r^{\Delta+\eta})$。在 $|z|\ge 1/M$，用反演交换内外，完全同理。对 $Mr<|z|=R<1/M$，以 $R$ 为单位，三个中心为 $0,z/R,\infty$。在三个固定相隔球上用[两端乘积界 (8)](band.md#两端各自保留全部衰减)，得
$$
      |\langle A(z)F_r^*J^*\rangle|
         \le C R^{-3}(r/R)^{\Delta+\eta} R^{\Delta+\eta}.
$$
球半径的固定几何倍数已收入常数。由此 (7) 的右侧为
$$
                O\big(r^{\Delta+\eta}(1+|\log r|)\big)
                           =o(r^\Delta).                            \tag{8}
$$
所有估计在固定复振幅紧集上一致。未微分的剩余项由两端的直接反射配对为 $O(r^{\Delta+\eta})$。除以两个无根的单窗函数，实磁腿换到复荷，得到[两团公式及其一阶变分](grading.md#条件和记号)。

至此[根重心的次数论证](grading.md)适用，得到所有磁矩的变分为零。整个推导对任一满足上述有限谱与共形输入的场成立。实际应用还需将格点的常列变分识别为这样的维数三响应，或证明另一种能保留 (8) 的表示。
