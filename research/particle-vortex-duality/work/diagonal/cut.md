# 高层截断的正积分与单站误差

**研究推导，待复核。** 沿用[固定高度探针](probe.md#结论)的选择。记最粗边长为 $M$，$\ell_j=-\log g_j$，$p_j=\ell_j^8$，$x_j=d5^{-j}$，$r_j=\mathrm{rh}(j)$。依[几何构造](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperGoodProof.lean#L303-L380)对给定 $\ell,K$ 固定各高度的半径，取环面足够大满足铺分。这里的 $K$ 为窗口参数，$\gamma$ 为**无移除递推**的衰减率。按[原参数顺序](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L55-L96)在选取 $K$ 时增加
$$
             K\gamma/200>8,\qquad K^2>6C_m+4,
$$
其中 $C_m$ 是小场解的常数。固定探针高度 $i\ge1$，取 $N>H>i$。

## 截断

记 $Y_H=(z,U)$，令
$$
 \begin{split}
 \mathcal W_H&=\{Y_H\colon\mathrm{omW}(K,H,\varnothing,Y_H)=1\},\\
 D_H^s(Y_H)&=\mathbb E_{H\to i}
                \bigg[\prod_{x\in T}(1+sO_x(Y_i))\ \bigg|\ Y_H\bigg],\\
 G_{H,N}(Y_H)&=\mathrm{GG}(\varnothing,0,N-H,H,Y_H).
 \end{split}
$$
$D_H^s$ 仅使用按原式归一的标量高斯核和键平均。对同一个 $M$，$\mathcal W_H$、$D_H^s$ 都与 $N$ 无关。存在不依赖于 $s,O$ 的正常数 $C_{N,M,H}$ 使
$$
     \boxed{\quad Z(s,0)=C_{N,M,H}
      \int_{\mathcal W_H} G_{H,N}(Y_H) D_H^s(Y_H)\,d\mathrm{vol}(Y_H).\quad}      \tag{1}
$$
站点用复 Lebesgue 测度，键用归一 Haar 测度。特别对实 $|s|<1$，$D_H^s$ 严格为正。

**证明。** 在[各步结构展开](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L87-L123)中选择无初始标记。由[族的并集公式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperPavF.lean#L46-L65)，置 $w=0$ 恰好保留每个 $h\ge H$ 的所有 $\mathrm{HO}(\sigma,h)$ 皆空的结构。按[保留集和结构三元组](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThree.lean#L58-L111)，这等价于上述各步的三元组都为空。确实每个违反元或领元至少触及一个铺分胞，且这些胞和第三组的每个胞均在该步保留区内。反向从最细无标记起向下递推。特别高度 $H$ 没有移除点或深点。这里空三元组只规定高处的结构标号，并未限制较粗步骤。

恢复[增广正律上的展开](probe.md#分量乘数)，先对末层全部失败集求和，所得因子是逐配置的 $1$。再从 $h=0$ 至 $H-1$ 逐步求和，[结构恒等式](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L87-L100)使各步的 $\mathrm{omW}$ 依次消去，只留下高度 $H$ 的 $\mathbf1_{\mathcal W_H}$。在此顺序中可先固定所有高斯噪声，依次给定比当前步骤更细的三元组，再求当前三元组的和。来自探针的乘积只读实际配置，故在求和中不变。随后先积分高度 $i$ 以下的核，由[探针恒等式 (2)](probe.md#选定稀疏平移)消去辅助事件，再积分至 $H$ 得 $D_H^s$。所有步骤只作有限求和及有限体积的绝对可积换序。这里较粗部分留下的条件恰是 $\mathrm{omW}$，不要求将低处有符号权重整体作正测度。

各高处的空三元组按[结构系数](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperThree.lean#L65-L90)只给活动站点的窗口乘积，另在最细处由[首步因子](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L70-L86)要求每个真曲率为主值曲率。对每步用[活动标签换元](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperOnen.lean#L36-L50)，保留集合为空。它给出 $\mathrm{GG}$ 的实标签与窗口以及只依赖边长和参数的正雅可比。此时必须检查最细的整数闭性。按[最细窗内面角界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopSumProof.lean#L157-L181)及其[常数代入](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopSumProof.lean#L577-L599)，每面主角绝对值至多 $1$。真曲率等于主值逐面确定唯一整数。各立方的有向主角和是 $2\pi$ 整倍数，绝对值至多 $6$，故为零，整数场闭合。参见[主角整数及闭性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperTopSumProof.lean#L199-L275)。未对非收缩二圈附加零周期约束。这样首步权重除一常数外就是最细主值作用，余下换元后的全部高处积分正是[活动递推](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperRegF.lean#L140-L148)。得到 (1)。

## 窗内可容许性

当 $H$ 足够大，在 $\mathcal W_H$ 上处处有
$$
 \begin{split}
 &g_H |z(q)|\le a_H=x_H+\sqrt{g_H}\,t_H,\qquad
        t_H=2Kp_{H+1}\le K^4 p_H,\\
 &|\nabla_U z(b)|\le t_H,\qquad
       |\arg U(\square)|\le g_H t_H.
 \end{split}                                                        \tag{2}
$$
这是[窗口](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperModG.lean#L39-L68)与[三类条件](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCndF.lean#L24-L38)的直接结果。这里 $x_H<\sqrt{g_H}$ 已成立。取 $R=r_H$，有 $K\ell_H\le R\le2K\ell_H$，所以
$$
         2R g_H t_H\le1,\qquad
         2a_H\le c_0/5,\qquad 3R g_H t_H\le c_1 .
$$
在每个站点应用[球内参考解](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmProof.lean#L1505-L1533)。解满足参考条件，场范数至多 $2a_H+3C_m R g_H t_H\le c_R$，曲率逐面至多
$$
        6 C_m R g_H t_H\,25^{-(N-H)}
                   \le K^6 R g_H p_H\,25^{-(N-H)} .
$$
右边正是[规定的曲率界](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L50-L53)。以上门槛只限制 $H$，对 $N>H$ 一致。对于空族、无开关、单点参数系统，这给[容许性](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L137-L179)的第三条。前两条自动，第四条也自动，因为保留集和外层均空，各测试元的角集非空。因而原归纳可直接在 $H$ 使用，无需重选极小的粗格距作一次新的末层气体分析。

## 有效密度

令 $V_{H,N}(q,Y_H)=\mathrm{eLh}(H,Y_H,q)+\mathrm{wLh}(H,Y_H,q)$。由[全高度归纳](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperIndF.lean#L182-L188)的[恒等式与局部误差](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperAdmF.lean#L197-L229)，在上述窗口内
$$
 \begin{split}
 G_{H,N}(Y_H)
   &=C'_{N,M,H}\exp\left(-\sum_q V_{H,N}(q,Y_H)+E_{H,N}(Y_H)\right),\\
 |E_{H,N}|&\le 2 M^3 5^{3H} e^{-\gamma K\ell_H/200}.
 \end{split}                                                        \tag{3}
$$
这里 $C'_{N,M,H}>0$，没有移除项，两个误差各取单点系统的范数。$5^{3H}e^{-\gamma K\ell_H/200}\to0$。

对固定的充分大 $H$，在[逐站极限](site.md#结论)的共同体积序列上，若 $N_j,N'_j\to\infty$，则
$$
 \sup_{q,\ Y_H\in\mathcal W_H}
       |V_{H,N_j}(q,Y_H)-V_{H,N'_j}(q,Y_H)|
                                      \longrightarrow0.              \tag{4}
$$
确实，径向规范在半径 $\lfloor R/4\rfloor$ 球内的键角至多 $2R g_H t_H$。按[折叠数据定义](https://github.com/marikgoldstein/qed3-mass-gap/blob/ae798153b56caf21b5efdfac843fa8aeece07744/lean/Paper/PaperCenF.lean#L56-L83)换回层单位，标量模至多 $a_H$，键角至多 $2R g_H t_H$。这两界随 $H$ 同时趋零，所以属于逐站极限的小球。对同一个站，折叠数据表在两个 $N$ 上完全相同。经典能量的换算为 $\mathrm{mE}/g_N^2=5^{N-H}\mathrm{mE}/g_H^2$，另一个读数是同站的 $\mathrm{WW}$。因此 (4) 对所有站及全部数据表一致。即使在环面上不能选单一全局小规范，这个比较也成立。
