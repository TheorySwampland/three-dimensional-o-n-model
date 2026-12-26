# 两侧温窗内的真实全格磁流估计

**条件推导，待复核。** 取[环面压强](pressure.md)的三维最近邻 XY 及热单位 $T_R=R^3p_R$，含 $d_0<2$、临界标准柱曲率一致有界。涉及磁源时加临界磁尺度 $v_s/v_l\lesssim(l/s)^{\Delta_*}$，$\Delta_*<1$。记 $b_\pm=\beta_c\pm L/T_R$，$L$ 任意固定正数。以下 $R$ 足够大，$C$ 可依赖 $L$、支撑和固定的倍率上限。全格律均指零场自由耗尽，**不在降温侧选择有向纯态**。允许自发磁化。

## 结论

在任意 $0\le J_e\le b_+$ 的有限自由子图或全格自由态中，取 $1\le s\le R$，按临界 $v_s$ 及尺度 $s$ 定义[磁流联合生成函数 (1)](background.md#结论)。则在各有限组源的复紧集上有一致界。若 $J,J'$ 在 $Q_{Ms}$ 内部相同，$M$ 大于支撑半径的充分大倍数且 $Ms\le R$，则有
$$
       \boxed{\quad
         |\partial_\zeta^{\mathbf k}\partial_t^{\mathbf m}
                    (\mathcal Z_s^J-\mathcal Z_s^{J'})(\zeta,t)|
                       \le C_\sigma M^{-\sigma},
                  \qquad 0<\sigma<2\gamma,\quad\gamma>1/2 .
       \quad}                                                       \tag{1}
$$
这里 $\zeta$ 是复磁参数，$t$ 是实流参数，两者在紧集内取，导数为任意固定阶。$Ms\le R$ 可换成 $Ms\le A R$，任意固定 $A$。$\gamma$ 是[有限尺度的严格小接线幂](prefix.md)，可依赖 $L$。误差对复流参数的紧集也一致趋零。两张图在所给大盒之外可完全不同。

若全格每边另有 $J_e\ge b_-$，则
$$
      G_J(x,y)\asymp v_{1\vee|x-y|_\infty}^2
              \qquad (|x-y|_\infty\le A R).
                                                                    \tag{2}
$$
上盖图的全正边界一臂有 $W_{b_+}(s)\le C v_s$，特别自发磁化至多 $C v_R$。对真实齐次 $b\in[b_-,b_+]$，$j_{b,e}=b\sin\nabla_e\theta$，还有
$$
        \|\mathbb E_b[j_{b,(0,e_i)}\mid s_{\partial Q_s}]\|_2
                                   \le C s^{-2}
                \qquad(1\le s\le A R).                            \tag{3}
$$
这里 $s_{\partial Q_s}$ 表整层自旋，范数可用 $Q_{4s}$ 的齐次自由盒或全格自由态。证明 (3) 不需要磁尺度条件。任意不均匀图只用光滑流窗界，未把 (3) 推到内部也不均匀的模型。

因此真实整空间的 $J_e=\beta_c+o(T_R^{-1})$，若小量对全体键一致，全部固定磁流响应回到**相同临界列**，含相位微分的接触项。对 $J_e=\beta_c+O(T_R^{-1})$ 的一般有号剖面，上述估计给进一步子列的联合紧性及短距稳定性。它们本身没有消去固定降温剂量在无穷远选态的可能影响。

## 磁上界

在 $b_+$ 取边长 $s$ 一胞，在胞内给同向场 $h=A/(s^3v_s)$。由平行场 Ginibre 与格胞平铺，
$$
    \log\mathbb E_{b_+}\exp\!\left(h\sum_{\square}s_x^1\right)
       \le s^3[P_\infty(b_+,h)-P_\infty(b_+,0)]\le C_{L,A}.
$$
最后用[有场压强 (3)](pressure.md#结论)。第一步同[全格下界 (5)](pressure.md#全格下界与跨面差)，只将键增量换成正场。二阶项非负，平移不变，取边长 $4s$ 的胞便给 $X_s(b_+)\lesssim X_s^c$。位置压缩给 $G_{b_+}(x,y)\lesssim v_s^2$，$s=|x-y|_\infty$。又由[一臂的体积比较](../../../ising-to-o-n/work/os/vector/twist.md#同样的柱体给出完整体积的一臂估计)，
$$
                    W_{b_+}(5s)^2
                     \lesssim\mathcal T_{b_+}(s)X_{2s}(b_+)/s^3
                     \lesssim v_s^2 .
$$
全正边界上界在删边图仍成立。固定扩大倍率可从一开始把 $R$ 换成 $A R$，因 $T_{A R}/T_R\lesssim_A1$。配合[最大升温下界 (2)](hot.md#同一原列的结论)和 Ginibre 得 (2)。任意尺度的有向磁化至多是全正边界一臂。没有用临界点等于有序阈值。

## 自由流指数矩只须短周期

对 $1\le s\le R$、支在 $Q_s$ 的 $C^{0,\alpha}$ 相位窗 $U$，$\alpha>1/2$，写 $I$ 为无源整数流，$A_e=s^{-1}U_i(w_e/s)$。则仍有[无源指数矩 (1)](../insertion/torus.md)，即 $\|U\|_{C^{0,\alpha}}\le1$ 时
$$
        \log\mathbb E_J e^{u(I,A)}
                \le C_\alpha(u^2+|u|^3),\qquad |u|\le c_\alpha s . \tag{4}
$$
证明中要排除对任意大环面低频的依赖。在[先复制整块](../insertion/torus.md#先复制整块)中选 $\ell\asymp s$ 为二幂，将有限子图嵌进边长 $N=2^j(2\ell)$ 的大环面，并增边至 $b_+$。仍按三轴反射复制，使 $A^{\rm rep}$ 有周期 $2\ell$。复制后先用[纯虚偏移的同号双盖 (1)](../../../ising-to-o-n/work/embedding/cover.md#同号纯虚双盖)，得
$$
 \begin{aligned}
     \log\mathbb E_J e^{u(I,A)}
       &\le (\ell/N)^3\log\mathbb E_{N,b_+}e^{u(I,A^{\rm rep})}\\
       &\le \tfrac18\log\mathbb E_{2\ell,b_+}e^{u(I,A^{\rm rep})}
              +\ell^3[P_{2\ell}(b_+,0)-P_\infty(b_+,0)] .
 \end{aligned}                                                       \tag{5}
$$
在每个方向依次加倍，带纯虚偏移的未归一压强不增，原大环面零场压强至少为体压强，故得第二步。末项由[压强余项 (1)](pressure.md#结论)有界。

在 $2\ell$ 上，所需[正弦模的有限归纳](../insertion/period.md#依历史纪录归一的高频估计)只读 $n\le2\ell$ 的二进压强、固定比例热迹和绕数方差。这些都有界。前两项直接用 (1) 号[压强结论](pressure.md#结论)和[热迹 (4)](../../../ising-to-o-n/work/continuity/winding.md#热迹和压强)。绕数方差上界用[锁定一层 (7)](../../../ising-to-o-n/work/continuity/winding.md#全部指数矩与固定端曲率)，在本尺度由柱曲率上界控制。于是按[横频分解](../insertion/torus.md#再分横向频率)在小环面取 $N=2\ell$，频率比较只下行至更小周期，得第一项至多 $C_\alpha(u^2+|u|^3)$。对 $|u|\ge1$ 可吸收 (5) 末项。对 $|u|\le1$ 用偶性及 $\cosh(uX)-1\le u^2(\cosh X-1)$，补回零点二次界。有限小尺度用固定边集上界。故得 (4)，以及任意固定参数的统一指数矩。全程不需要在 $s\gg R$ 保持周期正弦模有界。

## 混合源及预测

由 (4) 可在齐次 $b_+$ 的全格自由态应用[二次反射及多腿卷积](../insertion/fold.md#两个推论)。其所用无源指数矩只取 $O(s)$ 及以下的尺度，磁二次范数由上面的 $X_{Cs}(b_+)\lesssim X_{Cs}^c$ 控制。由[磁与虚相位分别增边](background.md#复域的一致界)，得 (1) 所用复紧集上一致界。同样在[远处正场的整数流指数矩](../shell/wire.md#仅两片有场时的比较)中，所需带源反射、无源指数矩和混合压强只用测试尺度的固定倍数。场点可以是一道整壳，因此[整壳条件响应](../shell/gram.md)的全部结论照旧。特别实相位下，给定 $Q_{C s}$ 的外层角后，磁流联合读数的条件均值仍在真律下有任意固定阶矩，见[条件矩 (4)–(5)](background.md#内部正实相位的任意矩)。这里任意外角时磁词上界只用了相应一臂和零场二点，均已得到。

现在用[有限尺度严格小接线幂](prefix.md)把两图在该壳上的边缘总变差控制到 $C M^{-2\gamma}$。沿用[实参数有限差分与解析延拓](background.md#改变远处的代价)即得 (1)。

再对齐次 $b$ 使用[小环面及盒壁差分](../shell/period.md)。需要的局部预测已证，正交及面对角迹只用可比于 $s$ 的周期，压强余项和标准柱均有界。[流方差差阵](../shell/difference.md)用到的整段小接线严格幂已由 (1) 号[有限尺度估计](prefix.md)提供。其后[双壳 Hilbert–Schmidt 证明](../shell/edge.md)不变，得到 (3)。这些步骤只需自由流的指数矩和远处两片正场的比较，未用磁尺度上界。特别远处强场的反射步骤中只用场指数的混合压强比，强度可任意大。

## 回到原临界列

设 $\sup_e T_R|J_e-\beta_c|=\delta_R\to0$。固定任意大 $M$，对参考温窗尺度取 $MR$，则 $T_{MR}|J_e-\beta_c|\lesssim M^3\delta_R$，故充分大 $R$ 时可一律用 $L=1$。将 $Q_{MR}$ 外改回临界，用 (1) 的实参数误差及复域紧性，常数和严格指数与 $M$ 无关。固定 $M$ 时余下的是趋零的紧支热表，[积分热对与接触项](blend.md)使每阶磁流系数回到原临界列。再令 $M\to\infty$ 即得结论。对复源用一致局部上界与 Taylor 系数唯一性。

固定有界剂量时同理，对 $s/R\to0$ 的小窗先取固定 $M$；此时 $T_{Ms}/T_R\lesssim(Ms/R)^{3-d_0}$，对 $Ms$ 可用固定温窗。故小窗回到相应尺度的临界响应。对 $s\asymp R$ 且降温剂量不趋零时，不能再将 $M$ 送至无穷而保留相同的温窗常数，(1) 在此没有给整空间降温的共同列唯一性。
