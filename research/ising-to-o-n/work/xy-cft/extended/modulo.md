# 有磁三层时的一枚非磁槽变分

**研究推导，待复核。** 三维最近邻临界自由 XY，固定任一伸缩不动磁聚点 $P$。不再要求[一枚非磁槽变分](response.md)的磁三层为空。写
$$
 S=S_{\rm mag}\oplus S_{\rm ex},\qquad
 S_{\rm act}=S_{\rm mag}\oplus S_{\rm bot},\qquad
                 S_{\rm bot}\subset S_{\rm ex}.
$$
这里 $S_{\rm ex}$ 包含所有实对称三次非磁态，$S_{\rm bot}$ 只取非磁三次正底态部分。允许有更低的非磁荷及其三次激发。$p_{\rm mag}$ 为磁投影，$\pi_{\rm bot}$ 为正底部分的投影。用[完整两端表](endpoint.md)及[实际混合读数](response.md#结论)的记号。

## 结论

对任意有限互离磁点词 $F$，避开原点，置
$$
 L_F(\beta)=[\phi_\beta(0)F]_P\qquad(\beta\in S_{\rm mag}).
$$
设 $m=\dim S_{\rm mag}$，选固定 $m$ 枚磁词组成列 $\mathcal B$，使 $L_{\mathcal B}:S_{\rm mag}\to\mathbb R^m$ 可逆。这由[球内磁词稠密](../copy/filter.md#磁模板对一份球面带的近似)和球反演即得。可取各词各自互离且离开原点的点表，任意小磁窗也可拆成点。记
$$
 \begin{aligned}
      c(F)&=L_F L_{\mathcal B}^{-1},\\
      c_j(F)&=A_{j,F}|_{S_{\rm mag}}\,
                       (A_{j,\mathcal B}|_{S_{\rm mag}})^{-1},\\
      Z_{j,F}&=A_{j,F}-c_j(F) A_{j,\mathcal B}.
 \end{aligned}                                                       \tag{1}
$$
$A_{j,F}$ 作用在**定标前标号固定的坐标空间** $S=S(P)$，内制备取[两点及混合矩阵定标后的实际表](matrix.md#给实基定标)。当 $m=0$，含 $\mathcal B$ 的项为零。$Z_{j,F}$ 在固定 $S_{\rm mag}$ 上逐格恰为零。下文 $f$ 取任意 $S_{\rm ex}$ 态。对 $z\in S_{\rm bot}$ 定义
$$
 \begin{aligned}
    J_F(z,f)&=\operatorname{Fp}\int_{\mathbb R^3}
                        [\phi_z(y)\phi_f(0)F]_P\,d^3y,\\
    J_F^\circ(z,f)&=J_F(z,f)-c(F)J_{\mathcal B}(z,f).
 \end{aligned}                                                       \tag{2}
$$
第一行在零点删球，扣去负幂及对数取常数项。第二行可以先相减，此时对数已消失。无需规定两枚物理场在磁三层以外的任何接触。

在趋于 $P$ 的实际段上，离两端趋于无穷处有
$$
 \boxed{\qquad
      Z_{j,F}=o(1),\qquad
          Z_{j+1,F}(f)-Z_{j,F}(f)
            = b J_F^\circ(\pi_{\rm bot}v(t_j),f)+o(a_j)\|f\|.
       \qquad}                                                      \tag{3}
$$
磁速度无贡献，无需任何自三点零条件。固定有限的分离读数族可取共同小邻域的任意小固定误差门槛，和[单槽版本 (2)](response.md#结论)相同。即使端点趋于该邻域内另一不动场 $Q$，只要在[共同物理谱窗](endpoint.md#结论)内且
$$
                          \dim S_{\rm mag}(Q)=m ,
$$
仍有 $Z_{j,F}\to0$。此处**无需**原来 $S_{\rm ex}(P)$ 的基向量在 $Q$ 处仍然非磁。

## 伸缩余项中的唯一歧义

使用[壳的矩阵余项](neutral.md#结论) $Y_{s,j}$。沿任意超滤令
$$
                 z_*=\lim\frac{-v(t_j)}{3a_j},
            \qquad z=\pi_{\rm bot}z_* .
$$
$z_*\in S_{\rm act}$，其非磁部分就是 $z$。在 $Y_{s,j}f$ 处，与任何磁外词配对只须读
$$
 \boxed{\quad
      p_{\rm mag} x_\rho(Y_{s,j}f)
         =\operatorname{Fp}\int L_s(y)\,
                  p_{\rm mag}[\phi_z(y)\phi_f(0)]\,d^3 y
                    +\rho^{-3}\beta_f ,
             \quad \beta_f\in S_{\rm mag}.
        \quad}                                                       \tag{4}
$$
$L_s=3\chi_s+y\cdot\nabla\chi_s$，与 $L_F$ 的下标约定不同。$\beta_f$ 可以依赖所取超滤，**不依赖**测试、壳半径和外球半径。

确实[两壳相减 (3)](neutral.md#两个半径之差)在磁投影中仍成立，因 $p_{\rm mag}[\phi_{p_{\rm mag}z_*}\phi_f]=0$，由荷乘积可知。对原点的融合在对数半径中仍是幂 $d-3$。在 $d=3$ 处，未乘 $L_s$ 的球面系数积分正是
$$
      \int_{S^2}p_{\rm mag}E_3Y(z,n) f\,dn
               =4\pi\,p_{\rm mag}\mathcal C(z) f=:h_f\in S_{\rm mag}.
$$
角平均只取对称层，等号按[物理自三点定标](transport.md#相邻通量差的首项)。因此带 $L_s$ 的对数项为 $3\rho^{-3} h_f\log(1/\epsilon)$。$\rho,s$ 同时乘 $L$ 后有限部分多出 $L^{-3}\,3\rho^{-3} h_f\log L$，故仍满足[跨固定步数的上盖 (4)](neutral.md#跨任意固定步数)。相减后的差如该页只在能量三，取得 (4)。对数不影响半径差的等式，因为两份截断在零附近相同。

## 单个磁词的导数

取[单槽变分 (3)](response.md#把参考的两枚磁腿保留到接触相消以后)的 $H_{j,F}(u;f)$，$\lambda=\exp u$，$0\le u\le b$。保持原点的 $W_j$ 不动，只移动磁腿。该处在原格的恒等式完全不使用磁三层条件。对 $f\in S_{\rm ex}$ 仍有 $H_{j,F}(u;f)\to0$，所以在[先小孔相消再取极限](response.md#先小孔相消再取连续极限)中，扣除了各环主项以后的固定紧段参考也趋零。散度与 $W_j f$ 同测的物理核在磁外词上只读 $z$。由 $z$ 的正底荷条件，磁点附近仍有 $O(r^{-\Delta})$ 和位置导数 $O(r^{-1-\Delta})$，故 (2) 首行只需在原点作上述有限部分。

将 $F$ 中所有位置乘 $\lambda$ 记为 $F_\lambda$，其腿数为 $p$。在 (2) 的零点球孔中改变量，得
$$
        \lambda^{3+p\Delta} J_{F_\lambda}(z,f)
                  =J_F(z,f)+(\log\lambda)L_F(h_f).
$$
原点附近留 $q=0$ 的固定壳，分部后含 $L_s$ 的积分按 (4) 抵消。余下的 $\rho^{-3}\beta_f$ 在远端正给中心点 $\phi_{\beta_f}$，归一因子同为 $\lambda^{3+p\Delta}$。因此
$$
 \begin{aligned}
 \lim\frac{\partial_u H_{j,F}(u;f)+ H_{j,F}(u;M_j f)}{a_j}
                  &=-3J_F(z,f)-L_F(\beta_f+3u h_f).
 \end{aligned}                                                       \tag{5}
$$
以上各步允许 $u$ 和分离位置随列变化，在同一紧集用同一壳即可。若 $\mathcal B$ 中各词腿数不同，分别用各自腿数的 $\lambda^{p\Delta}$，(5) 中 $L_F$ 的参数仍是共同的一枚磁三次向量。

## 取商与两端

先保持**固定**系数 $c(F)$，把 (5) 减去相应的 $\mathcal B$，末项严格抵消。为微分 $H_{j,F}(u;e^{uM_j}f)$，先在补了 $M_j$ 的整个导数上由[共同伸缩 (1)](probe.md#结论)取得 $O(a_j)$ 的全空间行范数。因 $e^{uM_j}f=f+o(1)$，(5) 对这一改动仍适用。此处允许该改动混入磁方向。回到相邻格长时 $T_j e^{bM_j}=1+O(a_j)$，而 $A_{j,F}-c(F)A_{j,\mathcal B}=o(1)$ 在**全部** $S$ 上成立。故积分后得到 (3) 使用 $c(F)$ 的版本。

由[有限检验的定标](matrix.md#给实基定标)，$A_{j+1,F}-A_{j,F}=O(a_j)$ 在全部 $S$ 上成立，$\mathcal B$ 同样成立。于是 $c_j(F)\to c(F)$，$c_{j+1}(F)-c_j(F)=O(a_j)$。在 $f\in S_{\rm ex}$ 上，$A_{j,\mathcal B}(f)=o(1)\|f\|$。把固定 $c(F)$ 换回 (1) 的逐时刻系数，差分只多 $o(a_j)\|f\|$，得 (3)。

最后先把固定邻域取得足够小，使 $A_{j,\mathcal B}|_{S_{\rm mag}}$ 在所有内段有共同有界逆。按[端点的整层识别](endpoint.md#稀有的整张表也只落在三)，在 $Q$ 的任一端点极限有一份实等距同构 $I:S(P)\to S(Q)$，$A_{j,F}\to L_F^Q p_{\rm mag}^Q I$。因此 $L_{\mathcal B}^Q p_{\rm mag}^Q I|_{S_{\rm mag}(P)}$ 可逆。因 $Q$ 的磁三层恰为 $m$ 维，$p_{\rm mag}^Q I|_{S_{\rm mag}(P)}$ 满，$L_{\mathcal B}^Q$ 可逆。$c_j(F)$ 的极限必为 $L_F^Q(L_{\mathcal B}^Q)^{-1}$。代回 (1) 即得整行极限为零，在任何超滤上都相同。
