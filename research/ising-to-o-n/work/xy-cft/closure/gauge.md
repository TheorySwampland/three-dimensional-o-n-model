# 磁词定标使各套网的逐荷作用均精确到一次活动

**原格研究推导，待复核。** C167 用 [C166 (2)](outside.md#两端检验) 的任一能层 $V_q$，配[两端的磁检验 (3)–(4)](../extended/moving.md#两端为任意能量的有限组磁检验)的定标。三次能层用[热两点 Gram](../extended/shape.md#对称三次层的单位)的附加选择，保留该处对逐荷对角及其补空间的左逆。$\Gamma$ 表物理荷群，$\mathcal G$ 表真实有限对称群。仍只在 C164 窗口工作。

## 结论

对 [C164](sum.md#同一套移动中心) 的每一套网和任一原格中心 $x$，在实际原始基有
$$
 \boxed{\qquad
             Q_{q,j,x}(\chi)=P_\chi+O(a)
                            \qquad(\chi\in\Gamma).
           \qquad}                                                  \tag{1}
$$
特别该壳配同位置的任意实际点列，在壳外的任一固定余量壁上即给出相应荷投影，误差 $O_m(a)$。常数允许依赖固定带、表和几何。对单一零荷的带已由 [C165 (2)](band.md#结论) 得到。

## 先平均整套网

固定 $j$ 和一套网，取其所有原格平移及 $\mathcal G$ 像，荷按群作用推前。相应 $Q$ 以均匀权平均记为 $\overline Q_\chi$。可在共同大周期上作平移平均，因为 $Q',J'$ 在各层用固定周期模板，本级至底级只用有限层，选任一被各周期整除的标量周期即可。壳的选择与平移相容。故平移平均后与中心无关。再按原格对称群取平均，使
$$
             g\overline Q_\chi g^{-1}=\overline Q_{g\chi}.
$$
这也可直接将原格列与行等变换元，壳的并列处理随网一起变换。特别左、右两端的平均相同，因为 $\vartheta\chi=-\chi$。因此对任意所用磁检验 $H_p$，
$$
        H_p\overline Q_\chi-\overline Q_\chi^{\mathsf T}H_p=O(a).
                                                                    \tag{2}
$$
此处 $H_p$ 表**实际**两端检验，$H_p^0$ 为基点值，$H_p\to H_p^0$。亦可用固定窄窗的版本，前述平均不作用于 $H_p$。

取所有这些网像及中心、荷上 $\|Q_{q,j,x}(\chi)-P_\chi\|$ 的上确界为 $\epsilon$。若 (1) 失败，可沿一列取 $\epsilon/a\to\infty$，而 C165 给 $\epsilon\to0$。下文每一处除以 $\epsilon$ 后均沿子列取极限。对每个网和中心有
$$
 Q(\chi)Q(\eta)=\mathbf1_{\{\chi=\eta\}}Q(\chi)+O(a),\qquad
                      \sum_\chi Q(\chi)=1
$$
由 C165 给出。故
$$
           D_\chi=\lim(\overline Q_\chi-P_\chi)/\epsilon
$$
满足
$$
    D_\chi P_\eta+P_\chi D_\eta=\mathbf1_{\{\chi=\eta\}}D_\chi,
       \qquad \sum_\chi D_\chi=0 .
$$
只在各自网的乘法展开后再平均，两份偏差的乘积为 $O(\epsilon^2)$。尤其 $D_\chi$ 只有一端为 $\chi$、另一端为异荷的块。令
$$
             X=\sum_\chi D_\chi P_\chi .
$$
则 $X$ 逐荷对角为零，$D_\chi=[X,P_\chi]$，且 $X$ 与 $\mathcal G$ 对易。第二式直接对 $X P_\eta$ 及 $P_\eta X$ 用上列等式。

## 用实际归一钉住平均

记 $\perp$ 为逐荷对角的补块。$H_p^0$ 按荷对角。由 (2)，$[H_p,P_\chi]=O(\epsilon)$，故 $H_p^\perp=O(\epsilon)$。对定标有限表令 $R_p=\lim H_p^\perp/\epsilon$。再按 (2) 取首项，得
$$
 \begin{aligned}
       0&=[R_p,P_\chi]+H_p^0 D_\chi-D_\chi^{\mathsf T}H_p^0\\
        &=[R_p+X^{\mathsf T}H_p^0+H_p^0X,P_\chi] .
 \end{aligned}
$$
对所有 $\chi$ 均成立，而中间三项的和只有补块，故
$$
                   R_p=-X^{\mathsf T}H_p^0-H_p^0X.
$$
按前引定标，存在保持按荷分块的左逆 $\Pi_q$，满足
$$
     \Pi_q((H_p-H_p^0)_p)=0,\qquad
        \Pi_q((X^{\mathsf T}H_p^0+H_p^0X)_p)=X .
$$
先只取补块再除以 $\epsilon$ 即有 $\Pi_q((R_p)_p)=0$。于是 $X=0$，全部 $D_\chi=0$，即 $\overline Q_\chi=P_\chi+o(\epsilon)$。上式允许把 $\mathcal G$ 下的平均检验作为定标条件，只要在 (2) 中对所取各群像先用相应的荷即可。特别适用于完整三次热两点归一。

## 回到每一套网

取达到至少 $\epsilon/2$ 的网像、中心 $y$ 和荷 $\chi$，该端记为右端。左端 $x$ 与 $y$ 保持单位时间方向的固定正距离，取整时误差趋零。记
$$
   D_R=\lim(Q_R-\overline Q_\chi)/\epsilon,\qquad
   D_L=\lim(Q_L-\overline Q_\chi)/\epsilon .
$$
对该网应用 C166 (2) 再减去 (2)，得
$$
                  H^0 D_R=D_L^{\mathsf T}H^0                      \tag{3}
$$
对两端固定时任意有限分离磁词的基点配对 $H^0$ 成立。取有限批共同测试即可，无须对变动长磁词取一致界。

这些 $H^0$ 的复线性包包含各个 $P_\eta$。确实按[两端磁检验](../extended/moving.md#两端为任意能量的有限组磁检验)的证明，对每个固定 $s>0$，两端的同能热向量 $\xi_s(f)$ 在各荷上均为单射，夹在其中的磁词和热步的代数强稠密于 $B(\mathcal K)^G$。故任意逐荷对角的有限矩阵均可由其压缩逼近。每张词先按自身的正总距离作同一伸缩，将两端送到当前固定位置，只多各点维数给出的非零标量。于是有限维中该线性包已含各荷投影。这里两端点可选在同一条时间轴，有限格的 $x,y$ 按同一空间格点取整，真时间轴反射仍准确。

将各个 $P_\eta$ 代入 (3)，$D_R$ 只有逐荷对角块。另一方面对该单网本身用 C165 的近似幂等，除以 $\epsilon$ 有
$$
                    D_R P_\chi+P_\chi D_R=D_R .
$$
故 $D_R=0$，与所选下界矛盾。得 (1)。此步保证一次精度对整张网成立，后续对多枚点的壳同时乘法不需假设不同位置的网选择独立。
