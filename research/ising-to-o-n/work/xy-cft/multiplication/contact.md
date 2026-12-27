# 维三磁响应与真实根方向有同一个核

**固定共形聚点上的推导，待复核。** 用[真实固定字母](../modulus/label.md#在真磁场上实现固定字母)及[整格势的谱 (1)](../modulus/packet.md#结论)的群 $B$、映射 $J_\lambda,U_\lambda$。只用基场的真实联合律。设 $a\in\mathcal E_3$，$\mathcal V(a)$ 是[参照二点扣除并恢复磁单位](../isolation/countable.md#从有噪格胞到任意秩等式场的可数性)后的全部磁窗矩响应。若取内部带符号置换不变的全部方向，使用同样的全磁矩测试，不在输出端作内部平均。记 $h=U_3a$，$q$ 是固定字母律，$\partial$ 为[根梯度 (2)](../modulus/letter.md#梯度和反向条件期望)。

有连续泛函 $D_a$ 作用于 $\mathcal S_2$，在字母柱 $F$ 上满足
$$
 \boxed{\quad
       D_a(F)=\sum_{i\in\mathbb Z^3}q[(\tau_i h)F]
             =\lim_{n\to\infty}\mathcal V(a)\big(\overline{(K^*)^n F}^{\,0}\big).
       \quad}                                                       \tag{1}
$$
这里横线表示在**初始细格单位**下给定真磁场，以固定近表 $W^0$ 独立生成字母后再取条件均值。$W^0$ 可取下述任一三角多项式概率核；$K^*$ 是原固定细到粗通道对测试的作用。右边只把有限步的真磁测试交给物理变分，不对随 $n$ 变化的测试另取误差上界。$D_a$ 是[形式驻定方程](../relative/formal.md#输入的精确意义)取势 $\epsilon h$、$\epsilon^2=0$ 的一阶泛函。特别地，
$$
     \boxed{\qquad
       \ker\mathcal V=\ker D=\ker(\partial U_3)\quad
                              \text{在 }\mathcal E_3\text{ 上}.
       \qquad}                                                       \tag{2}
$$
因此非零的**驻定根方向**恰对应非零的归一磁场响应。不要求能量三全空间都给非零方向。

## 固定小球与一格的接触

写 $a_{x,d}$ 为径向向量 $a$ 在球 $B_d(x)$ 的球面芽上的普通变量， $H_{x,d}=d^{-3}a_{x,d}$。空间初级性见[低能读数](../modulus/packet.md#低能读数在一步下封闭)。记 $M_{x,d}^j=d^{-\Delta}m^j_{x,d}$ 为相同归一的磁初级态。所有这些单位态都有任意固定阶矩，且给定较大同心球芽的预测由 $d$ 换为较大半径即可，见[固定小球的代表](../modulus/hole.md#固定小球中的精确代表)。令
$$
         C=[-1/2,1/2]^3,\qquad H_d=\int_C H_{x,d}\,dx .
$$
平移伸缩在普通二阶上强连续，可先用光滑磁窗柱逼近，故下文位置积分可取普通随机变量的积分。

在[重块 (1)](../modulus/label.md#在真磁场上实现固定字母)的近表球内部，取等变的 $W^0$，每个分量是有限个紧支光滑磁窗读数的三角多项式，和恒为一，各自有正下界。这种核可先把理想表的实变量在大盒外接到一个固定的不变正概率，周期延拓，再作非负 Fejér 逼近及有限群平均。只需在基场二阶下逼近，故可以严格落在球内。$W^n=\Gamma^n W^0$ 和固定 $W$ 都支在 $Q_{u_0}$，可将 $u_0<u<1/2$ 稍放大一次。选 $2d<\min(u-u_0,1/2-u_0)$，则 $x\in C$ 的 $B_d(x)$ 至多触到第零格的读数支撑，触到时整个球在 $Q_u$ 中。

两点系数记为 $\lambda$，即[磁腿三点 (2)](../isolation/insertion.md#单磁腿附近)。内部有限群也使这矩阵为标量。写 $\omega=4\pi$。对光滑磁窗的指数 $T_f=\exp(\mathrm i\Phi(f))$，物理响应可由
$$
 \begin{aligned}
  \mathcal V(a)(T_f)=\lim_{\rho\downarrow0}\int_{\mathbb R^3}
   \big\{&
    E[H_{x,\rho} T_{f\mathbf1_{B_\rho(x)^c}}] \\
     &-(\omega\lambda\log(1/\rho)+c)\,
                    \mathrm i\sum_j f_j(x)\langle m^j(x)T_f\rangle\big\}\,dx .
 \end{aligned}                                                       \tag{3}
$$
得到。常数 $c$ 包括参照对的常数和恢复磁单位的倍数，因为第二行去掉括号中的系数后积分就是 $T_f$ 的共同振幅导数。式 (3) 由[指数窗的孔极限](../isolation/insertion.md#指数窗和孔的极限)及球面芽分隔得到。该处的整函数估计对任意固定个实窗的复系数紧集成立，故若全磁矩变分为零，(3) 也为零。

先构造一个支在 $Q_u$ 的等变有符号核 $V^0$。它逐样本和为零，具有全部有限矩，并使对每个柱 $F$ 有
$$
 \begin{split}
     \mathcal V(a)(\bar F^{\,0})&=\mathfrak D(W^0,V^0;F),\\
     \mathfrak D(W',V';F)&=
           \sum_i E[(\tau_i H_d)\bar F^{\,W'}]
                          +\sum_i E[\bar F^{\,W';i,V'}].
 \end{split}                                                        \tag{4}
$$
$\bar F^{\,W';i,V'}$ 是在第 $i$ 个输入把条件概率 $W'$ 换成有符号核 $V'$ 的多线性项，不读 $i$ 时为零。

对 $x\in C$，若 $B_d(x)$ 不触到 $Q_{u_0}$，在 (3) 中这一格的贡献已是 $H_{x,d}$ 的普通配对，不需调整。若触到，在一个 $W^0_c$ 的三角展开中取一项 $T_f$。把 $B_d(x)$ 外的指数因子保留，内端取给定半径 $d$ 球芽的条件期望 $\mathsf Q_d$，省略中心 $x$。记
$$
   T_{r,s}=T_{f\mathbf1_{\{r<|\cdot-x|<s\}}},\qquad
   L^j_r=\mathsf Q_d(M^j_{x,r}T_{r,d}),\qquad
   Z_r=\mathsf Q_d(H_{x,r}T_{r,d}).
$$
则 $L^j_r\to L^j_0$，且
$$
       Z_r-(\omega\lambda\log(1/r)+c)\,
                         \mathrm i\sum_j f_j(x)L^j_0               \tag{5}
$$
在 $r=d2^{-k}\downarrow0$ 时有极限。两者均在任意固定 $L^p$，$1<p<\infty$ 中收敛，对 $x$ 的上盖一致。$L^j_0$ 配球外指数及其它字母给 (3) 的带点期望，由[单磁点的壳估计](../isolation/insertion.md#冻结伸缩指数)或以下相同的望远镜估计。

具体地，$L_r^j-L_{2r}^j$ 只需把 $T_{r,2r}-1$ 乘 $M^j_{x,r}$，故代价 $O_p(r^{3-2\Delta})$。$Z_r-Z_{2r}$ 同样只多一枚 $H_{x,r}(T_{r,2r}-1)$。把增量换成 $\mathrm i\Phi(f\mathbf1_{\{r<|\cdot-x|<2r\}})$，再把外指数换成 $T_{4r,d}$，两项代价均为 $O_p(r^{3-2\Delta})$。将剩下的 $H_{x,r}$ 与线性窗的乘积预测到半径 $4r$ 的球芽。它为奇，范数为 $O_p(r^{-\Delta})$，磁层投影由三点公式恰为
$$
             \sum_j M^j_{x,4r}\,\mathrm i\lambda
                 \int_{r<|y-x|<2r}|y-x|^{-3} f_j(y)\,dy .
$$
可将磁窗先限于严格开环再取极限。系数为 $\mathrm i\omega\lambda(\log 2) f_j(x)+O_f(r)$。余项乘外指数以后按 $T_{l,d}-T_{2l,d}$ 和末项一展开。在 $l\ge4r$ 的每一项先以[高带的弱矩传播 (2)](weak.md#固定带以上的预测)传至 $l$，用稍高的有限矩做 Hölder，得到
$$
        C_p r^{-\Delta}(4r/l)^{\Delta+\eta}l^{3-\Delta}
$$
及末项 $O_p(r^\eta)$。这里 $\eta>0$ 小于奇谱隙、$1$ 和 $3-2\Delta$。按 $l$ 求和并换 $L^j_{4r}$ 为 $L^j_0$ 即得 (5)。

将 (5) 的极限乘回 $B_d(x)$ 外的指数，再减 $H_{x,d}T_f$，按 $W^0_c$ 的三角展开求和，最后对触到 $Q_{u_0}$ 的 $x\in C$ 积分。这就定义 $V^0_c$。它只读 $Q_u$，且对常数一给零，故所有字母分量之和为零。可以在三角展开时先合并同频项，和为一是磁窗参数的恒等式。也可将所得核按 $B$ 平均。核的作用是把同格的球芽预测和单腿扣除同时替换，球外其它字母不变，逐格故有 (4)。

为说明无穷远和换极限，若 $F$ 支在 $B_l$，$|i|>C_1(1+l)$ 时可对 $\tau_i H_d$ 及中心化的 $\bar F^{\,W'}$ 各用一只半径 $c_1|i|$ 的互离球。第一端给 $O(|i|^{-3})$，另一端由正能量隙给 $O(((1+l)/|i|)^\Delta\|\bar F^{\,W'}\|_2)$，两者先各取球芽再配对。近端用普通二阶。故第一和绝对收敛，对有界柱和所有这些概率核有共同可和尾。第二和只含读到的位置。这也证明了 (3) 中远处的换元合法。

## 逐次重块只留下一个收缩核

记 $G_n=D\Gamma(W^n)$，$G=D\Gamma(W)$。对任意一份概率核 $W'$，令
$$
  R(W')_c=\int_{\{x\in C:B_d(x)\cap Q_{u_0}\ne\varnothing\}}
       (H_{x,d/b}-H_{x,d})(W'_c-p_c)\,dx ,
$$
其中 $p$ 是常数不变概率。由同心分隔，差项对球外配对为零，所以上式可在 (4) 中代替把 $H_d$ 改为 $H_{d/b}$ 的差。它也是支在 $Q_u$、和为零的等变核。令
$$
                  V^{n+1}=G_n V^n+R(W^{n+1}).                        \tag{6}
$$
则精确有
$$
       \mathfrak D(W^n,V^n;K^*F)
                       =\mathfrak D(W^{n+1},V^{n+1};F).
$$
事实上 $b^3$ 个子格物理积分缩至同一个粗格时，能量三的因子与积分 Jacobian 相消，合成 $H_{d/b}$。概率更新为 $\Gamma W^n$，任一子字母的有符号替换求和恰为 $G_n V^n$，因为通道固定、各块不交。最后换回 $H_d$ 就给 (6)。这里**没有**把随步数增大的初始测试重新按变化的磁维数伸缩；(3) 对初始细格已做完全部扣除。

由[等变核收缩 (2)](../modulus/label.md#在真磁场上实现固定字母)的微分证明，$G_n,G$ 有共同二阶上界 $\rho_*<1$，因为所有 $W^n$ 都在近表球内部且有正下界。又 $W^n\to W$ 于各有限矩，故 $R(W^n)\to R(W)$ 于二阶，且对任何固定二阶核 $V'$ 有 $G_nV'\to GV'$ 于二阶。后一句先截断 $V'$，用有限子格乘积的连续性，再去截断。于是 (6) 的收缩给
$$
        V^n\longrightarrow V=(1-G)^{-1}R(W)\quad\text{于二阶}.
$$
$V$ 有某个 $2+\varepsilon$ 阶矩。确实 $R(W)$ 有全部有限矩，$G^jR(W)$ 在二阶按 $\rho_*^j$ 衰减，四阶至多增长 $b^{3j}$，逐项插值后求和即可。

在固定字母律 $q$ 令 $\widetilde h=\mathcal R H_d+I(V)$，用[后验读数 (4)–(6)](../modulus/label.md#从一格字母读到全部有限能带)得 $\widetilde h\in\mathcal S_2$ 且 $J_{\le3}\widetilde h$ 仅有 $J_3\widetilde h=a$。因为 $H_{x,d}$ 的各低能读数与在球心的初级态相同，平移只升能，格胞体积为一。又由[物理变量与有符号核的传播 (3)–(4)](../modulus/packet.md#真实字母和局部物理变量的两种传播)，
$$
       \mathcal P\widetilde h
          =\mathcal R H_{d/b}+I(GV)
          =\mathcal R H_d+I(R(W)+GV)=\widetilde h .
$$
由整格势谱的唯一性，$\widetilde h=U_3a=h$。对 (4) 迭代 (6) 再取极限，有限项用二阶收敛，远端用已给的共同尾。所得 $\mathfrak D(W,V;F)$ 正是 (1) 的平移和，证明 (1)。对半宽 $l$ 的柱函数，最后这份和的绝对值之和至多 $C(1+l)^3\|F\|_{L^2(q)}$，因为 $\|\bar F^{\,W}\|_2\le\|F\|_2$，且 $I(V)$ 满足二阶界。故可延到 $\mathcal S_2$，每次仍可交换分层和位置。

## 取根与驻定泛函

显然 $D_a(1)=0$。若 $D_a$ 对所有柱函数为零，取任意不读根的柱 $g$，记 $\pi_c=q(A_0=c\mid A_{\ne0})$。由[真实规格的指数层尾](../relative/formal.md#条件算子与两种消去)，$g(\mathbf1_{\{A_0=c\}}-\pi_c)\in\mathcal S_2$。将 $D_a$ 作用于此测试并按根条件化，得到
$$
       E\left[g\pi_c\left(\partial_c h-\sum_{c'}\pi_{c'}\partial_{c'}h\right)\right]
                    =0.
$$
可先逐层逐位置求差，绝对收敛由[根梯度 (2)](../modulus/letter.md#梯度和反向条件期望)及上一节的平移和上界。因 $\pi_c$ 有正下界，且参考字母的分量为零，得 $\partial h=0$。与 (1) 及[零梯度推出零响应](null.md)合并即得 (2)。

最后令 $\mathcal L'_h$ 为 [一次后验插入](../relative/graded.md#有限阶混合算子)。因 $\mathcal P h=h$，根导数满足驻定方程到一阶，见[真实后验的根更新 (3)](../modulus/letter.md#梯度和反向条件期望)。在 $\mathcal S_4$ 上有
$$
       q(\mathcal L'_h F)=D_a F-D_a(\mathcal L F).
$$
展开单次条件协方差并取 $q$ 平均，第一项为 (1)，第二项按粗格胞合并便是 $\sum_i q[(\tau_i\mathcal P h)\mathcal L F]$。这里可先对全输出表条件化后逐位置插入，有限和放开由[逐阶上盖](../relative/graded.md#有限阶混合算子)的空档估计；第二项的绝对可和也由 $K^*\mathcal L F\in\mathcal S_2$ 与 (1) 的界给出，因为一步 $K^*$ 只将支撑半宽乘固定倍数并作二阶收缩。因此 $q+\epsilon D_a$ 是唯一的归一不变泛函，由[反向指数收缩](../relative/graded.md#反向指数收敛保留)。这给真实根方向的物理解释，尚未对高阶驻定弧给出相同公式。
