# 有限高度的插入不含能生成低底荷的三次正底轨道

**原格研究推导，待复核。** 取三维临界自由 XY 的不动磁聚点 $P$。若 $d_\chi=3$ 是非磁荷底能，写 $O(\chi)$ 为[共轭和内部反射生成的轨道](alphabet.md#真格与球图)。定义有限组
$$
 \begin{aligned}
    \mathcal D_- &=\{\chi\ne1:d_\chi<3\},\\
    \mathcal D_3 &=\{\chi\ne1:d_\chi=3,\quad
              \langle O(\chi)\rangle\cap\mathcal D_-\ne\varnothing\},
                \qquad \mathcal D=\mathcal D_-\cup\mathcal D_3 .
 \end{aligned}
$$
这里 $\langle\ \rangle$ 表特征标群中生成的子群。以下把[一次实际速度的限制](compatible.md)推广到任意真壁输入，没有预设它只在三次或其梯度上有质量。

## 结论

在一列实际访问 $I_j=[l_j,r_j]$ 上，$l_j\to\infty$，原磁律一致趋于 $P$。记 $t_j\in I_j$，$R_j=e^{t_j}$，$T_j=r_j-t_j\to\infty$。存在 $\lambda_*>0$，使对支在 $Q_{R_j}$ 内的任意原格读数 $X_j$，
$$
 \begin{gathered}
      \limsup m_{R_j}(X_j)<\infty,\qquad
       \limsup T_j^{-1}\log^+
          \left\|E_p[X_j\mid S_{R_j}]\right\|_{L^2(q_{R_j})}
                                                   <\lambda_*\\
       \Longrightarrow\qquad
         \boxed{\quad Q_\chi x(X)=0\qquad(\chi\in\mathcal D).\quad}  \tag{1}
 \end{gathered}
$$
$x(X)$ 在任一超滤上按[完整物理球面展开](../pairball/radial.md#结论)读取。对每一枚所列特征标，整份荷都消失，包括其余高能带。$\lambda_*$ 只看 $P$。$q_{R_j}$ 为四倍自由盒。

## 从同一球面向量取得正底点

$\mathcal D_-$ 已由[低底荷的高度限制](restriction.md#结论)排除。对每一 $\chi\in\mathcal D_3$ 固定一份从 $O(\chi)$ 乘出非平凡低底荷的有限词，公用长度上界 $k$。取 $\lambda_*$ 充分小，使 $4k\lambda_*$ 严格低于原高度限制允许的上确界指数，并保留一次二阶限制。先将 $X$ 换成本壁预测，再在 $e^{3\lambda_*T_j}$ 处截幅，损失的 $m$ 趋零。分实虚部和正负部，若 (1) 失败，至少一份非负读数保留某一所列三次底能的荷。其球面向量在足够大球上非负，且在该荷的正单位底态上有严格正投影，见[正锥](../pairball/shell.md#结论)及[正底层](../fixed/cone.md#径向热步与单重底层)。

将此非负读数再按内部反射和时间反射平均。所需角反射均精确保持实际高度与 $m$。底态系数在各荷非负，反射所生成的各枚荷的正底态均搬到对应正底态，见[真格点的作用](alphabet.md#一枚点的读法)。对厚壁输入可在远处按一枚正底态外测读取同一结论。故所选 $O(\chi)$ 的每个底态系数皆为正。低于三的非磁荷对平均后的输入仍全消失，因它同样满足原高度限制。取一份有界磁词组合消去从真空至三的全部磁坐标，所用真格磁点可取自身分离小壁上的有界预测，如[有界磁列](lowgraph.md#选取有界的磁列)。所得 $Y$ 在半径 $L_0$ 球的向量为
$$
         L_0^{-3}\sum_{\alpha:\,d_\alpha=3}
                   c_\alpha v_\alpha+z,\qquad
      c_\alpha\ge0,\quad c_\alpha>0\ (\alpha\in O(\chi)),\quad
                \mathbf1_{[3+\delta,\infty)}(D)z=z
$$
对某个 $\delta>0$。右侧求和只指非磁荷。$Y$ 的上确界仍至多 $C e^{3\lambda_* T_j}$。

在固定大的外壁 $s R_j$，可用这些正底点的真格缩点代表 $Z_{\alpha,\epsilon}$ 替代 $Y$。更精确地，由[远壁逼近式 (4)](restriction.md#在远处一张壁上逼近正底标记之和)的证明，
$$
        \lim_{\epsilon\downarrow0}\limsup_j
          m_{sR_j}\left(Y-\sum_\alpha c_\alpha Z_{\alpha,\epsilon}\right)
                              \le C s^{-3-\delta}.
                                                                    \tag{2}
$$
极限按所取超滤。必要时减小 $\delta$。该证明只用同一最低带以上的谱隙、完整热向量和单镜到壁的传递，允许该带取三。每项在固定的 $\epsilon$ 下由原点真核实现，归一以 $R_j$ 为单位。

## 多份互离输入

设 $\alpha_1\cdots\alpha_m=\beta\in\mathcal D_-$ 是所选见证，$m\le k$。在 $sR_j$ 的物理单位中取盒内 $m$ 处严格互离、有序的固定中心，放 $s^3 Y$ 的各个平移。$s$ 充分大使其原始支撑互离。先固定 $s$，大盒外的 $m$ 有界，直接用每个插入自身的固定比例壁及[分离多盒](../transmission/finite.md#一份真场上的多盒)。上确界至多 $C_s e^{3m\lambda_*T_j}$，新单位到右端的时间是 $T_j-\log s$，趋于无穷。故在充足远处配荷 $\bar\beta$ 的正底点必为零，因[原低底荷消失](restriction.md#结论)消去整份 $\beta$。

另一方面在每一处按 (2) 用 $s$ 的小固定倍数作壁距，乘 $s^3$ 后误差至多 $C s^{-\delta}$。其余各个插入在自己的壁费用有界。先在格长上逐处切出四倍盒，再送缩点，可同时换成同一正底组合在这些中心的物理点。送 $s\to\infty$ 得
$$
       \left[\prod_{i=1}^m\left(\sum_\alpha c_\alpha
                                  \phi_{v_\alpha}(x_i)\right)
                              \phi_{v_{\bar\beta}}(x_*)\right]_P=0 .
$$
选 $x_*$ 在所有中心的严格正时间之外。左边展开后每项非负，见证给出的一项严格正，由[全部正底态的保正配对](../fixed/fusion.md#结论)。矛盾。可先固定一份远而有限的 $x_*$，全程只动各个大小固定比例的互离小壁。(1) 得证。
