# 完整字母环的普通分隔已使正驻定磁场的球面芽成为 Markov 界面

**条件推导，待复核。** 采用[实际磁核及整层逼近](magnetickernel.md)的正驻定场 $P$ 及其字母律 $p$。本页只再假定一条**不带权**的分隔。给一条完整的 $p$ 字母环（球、坐标长方体分别取同形内外两层），直径为 $O(n)$，厚度至少 $c_0 n$，只读环内端和外端的两份字母在给定整环后的平均条件总变差为 $o(1)$，$n\to\infty$。要求每个固定 $c_0>0$，端点可到环带的两侧边缘，任意固定比例的几何上盖，允许先只用有限外端。对每条固定比例的几何可用不同的 $o(1)$。允许伸指数尾。若只对立方环给出[完整报告型估计](../relative/matched.md#真实报告环的分隔)，(1) 先只在立方体上使用。球环和长方体环的使用须保留各自相同的局部检验及穿带证明。**不需要**异侧样本、拼接、档间比较、任何单个值上的条件上盖。结论只对确有这种 $p$ 分隔的实参数。

用 $\mathcal M(O)$ 表开集 $O$ 中真实磁窗生成的完备事件域。令 $D$ 为球或坐标长方体内部，$D'$ 为其闭包的外部，边界为 $S$。$S^\epsilon$ 是开 $\epsilon$ 邻域。则
$$
 \boxed{\begin{gathered}
      \mathcal J_S=\bigcap_{\epsilon>0}\mathcal M(S^\epsilon)
                       =\mathcal M(D)\cap\mathcal M(D'),\\
       \mathcal M(D)\ \perp\!\!\!\perp\ \mathcal M(D')
                                                    \mid\mathcal J_S .
 \end{gathered}}                                                     \tag{1}
$$
两侧的任意薄开带都包含 $\mathcal J_S$。球面反演固定其上的全部变量，$L^2(\mathcal J_S)$ 通过球内向量的预测与[径向反射空间](highcut.md#磁概率空间的实际谱)等距。特别即使真实磁聚点以外的参数未给另一套真角，球面上的二阶投影仍可实际使用。

## 固定开带

取以 $D$ 中心为原点的缩放，$W_\epsilon=(1+\epsilon)D\setminus (1-\epsilon)\overline D$。先取足够小固定 $\epsilon$，以及紧支在 $(1-\epsilon)D$ 及 $((1+\epsilon)\overline D)^c$ 的模一磁柱 $F,G$。格宽 $a\downarrow0$，记 $Y_a$ 为整胞落在 $W_\epsilon$ 的全部 $p$ 字母。实际内外两端的磁柱用同一格宽的字母按[普通二阶逼近 (3)](magnetickernel.md#越来越细的字母恢复真磁场)替换，条件期望及条件乘积的平均误差均趋零。用假设于是有
$$
         \left\|E[FG\mid Y_a]-E[F\mid Y_a]E[G\mid Y_a]\right\|_1
                                             \longrightarrow0 .   \tag{2}
$$
几何边缘的取整只需在 $W_\epsilon$ 内留一条厚度为固定正比例的小带。若在小带两侧另给本端已经读出的其它资料，由[条件积比较](../interior/mask.md#条件总变差)只损常数。此处**没有**让同一格里的私有数同时供给不交的两端。

给磁场后 $Y_a$ 只读带内场和独立私有数。故对 $X=F,G,FG$，
$$
     E[X\mid Y_a]=E[E[X\mid\mathcal M(W_\epsilon)]\mid Y_a],
       \qquad
     E[X\mid Y_a]\longrightarrow E[X\mid\mathcal M(W_\epsilon)]
                                            \quad\text{于二阶}.
$$
第二式用投影的最小二乘性和同一份带内字母的恢复。由此 (2) 在给定整条磁带时恰是条件独立。

## 收到面上

对任意紧支在 $D,D'$ 中的磁柱令 $\epsilon\downarrow0$，按逆向鞅收敛得给定 $\mathcal J_S$ 时的独立，再用稠密性放开。$\mathcal J_S$ 的二阶变量在任意窄双侧带内可测。把它按 $1\pm 3\epsilon$ 变换，原先在 $W_\epsilon$ 内的支撑被送入相应单侧薄开带。在 $L^2(P)$ 中伸缩强连续，因对固定窗有二点连续性，且该群等距。故 $\mathcal J_S$ 确实在每一侧的任意薄开带内。已得条件独立使任何两侧共同变量在给定 $\mathcal J_S$ 后条件方差为零，即得 (1) 第一行。

球面情形，反演 $\theta$ 保持芽，亦为普通二阶的自伴对合。对芽中变量，用内端可测性及反射正性有 $\langle \theta f,f\rangle\ge0$，故 $\theta$ 在芽上为恒等。于是对所有球内二阶变量 $f,g$，
$$
             \langle [f],[g]\rangle
               =\left\langle E[f\mid \mathcal J_S],
                                E[g\mid \mathcal J_S]\right\rangle .
$$
任意芽变量自身是球内可测的，所以上述等距为满射。同心球放大时的两份芽预测由 (1) 的分隔满足塔式，已识别为实际的径向热转移。

## 给定字母时的磁端点

另若在原 $p$ 字母环中允许用两端更细任意多层的全部字母，保留同一半宽上盖，则在同样的完整环条件下，可以读两端的任意紧内磁变量，保持同一上盖。做法是先给定最细一层的 $P$ 核，逐步上行得到所需的已给字母环。由[精确核方程](magnetickernel.md#真实核的收缩)，环与实磁场的联合律保持，内外两端用最细层逼近即可。对完整端点的总变差，先对两侧各一组有限分箱求和，取极限后才取有限分箱上确界。分箱可取边界零质量的一列磁窗分箱，任意真实端点再用鞅收敛。该附加形式不用于 (1)。
