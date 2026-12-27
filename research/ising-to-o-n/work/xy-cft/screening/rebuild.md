# 由第一色场律重构整份双色磁场

**研究推导，待复核。** 取三维最近邻零场自由 XY 在 $\beta_\chi$ 的两份[伸缩不动磁聚点](../surplus/rigid.md#结论) $P_1,P_2$。使用各自的[完整物理共形网](../fixed/group.md)、[物理首层](low.md)、[第一色的两盘期望及远移](../hitting/separate.md)及[横色两腿的非消失 (6)](../hitting/first.md#一个排除零投影的条件)。最后这项的乘积真空恒定性用[独立磁投影 (1)](../pairsector/translate.md#两次独立平均)，见[两张横色单场空间 (2)](../hitting/even.md#一只移远的第三盘)。本页只取该处的 (2)，无需先识别整个横色反射偶部。

## 结论

记两实色为 $X_i,Y_i$，按每色单位距离二点为一定标。则
$$
 \boxed{\qquad
     \mathcal L_{P_1}(X_1)=\mathcal L_{P_2}(X_2)
          \quad\Longrightarrow\quad P_1=P_2 .
       \qquad}                                                     \tag{1}
$$
只给一只非空开球中纯第一色的全部窗矩也够。两点确定 $h=\Delta$，再由平移伸缩得整空间各有限表。场律的矩确定性用[局部指数矩](../companion.md#有界局部函数的指数矩)。这里不另给一对 $Y$ 的混合矩，不预设任何模型的所有物理激发均由磁场产生。

在第 $i$ 份模型，写 $\mathcal K_i,\mathcal H_i,\mathcal X_i$ 分别为完整物理空间、双色磁空间及第一色词空间，$\Pi_i$ 为到 $\mathcal X_i$ 的正交投影。第一色场律相同，使两份 $\mathcal X_i$ 由同一词酉识别，以下记作 $\mathcal X$。由[实时间整向量 (1)](../fixed/entire.md#估计与结论)及[球面换图](../fixed/cayley.md#映射)，这份识别保持实时间第一色指数、真空、平移及共形酉。单枚 $Y$ 生成的闭子空间 $\mathcal Y_i$ 也有同词酉识别 $V_Y$，可先在各模型中用内部正交变换交换两色，再只在单场空间使用第一色的识别。特别它将球心向量 $m_{Y_1}$ 送到 $m_{Y_2}$。

## 两场之间的局域映射

取时间零开圆盘 $D$，记其物理代数为 $\mathcal R_i(D)$，第一色局部代数为 $\mathcal A_i(D)$。后者的真空表示在 $\mathcal X$ 上相同。由[一只盘及整个外部 (1)](../hitting/separate.md#先在一只盘及其整个外部取期望)，存在正规保幺完全正映射
$$
        E^{ji}:\mathcal R_i(D)\longrightarrow\mathcal A_j(D),
              \qquad E^{ji}(B)\Omega_j=\Pi_i B\Omega_i .
                                                                    \tag{2}
$$
右边经 $\mathcal X$ 识别。即先压到共同的 $\mathcal X$，再用 $\mathcal A_j(D)$ 的忠实正规表示取回。对 $\mathcal R_i(D)'$ 同样有值在 $\mathcal R_j(D)'$ 的映射，因其小代数在 $\mathcal X$ 的像就是第一色盘代数的对易子。可以取 $j=i$，此时即原文的条件期望。对有界局域输入用包含它的大盘时，由更大盘的真空分离性，各次取值一致。映射与平移相容，第一色的有界局部算子在左右因子上都可直接搬过去。

取两只闭包正离的有界盘。则
$$
      E^{ji}\big(\mathcal R_i(D)\vee\mathcal R_i(F)\big)
                         \subset\mathcal R_j(D)\vee\mathcal R_j(F).
                                                                    \tag{3}
$$
确实对补集内每个小盘也可用外部版本 (2)，每份所得算子在目标空间有同一真空像。在共同大盘外，外部版本与原值同属相应小盘的对易子，由真空分离相等。沿补集内相邻有开交的小盘链延续，两份外部值都与开交中的小盘代数对易，故仍相等。由[补集的连通性及两盘对偶](../hitting/separate.md#两盘的补集)即得 (3)。这里只在两场之间识别第一色真空表示，没有对各自物理补代数作共同张量分解。

## 乘积真空上的部分等距

按[远移及乘积真空](../hitting/separate.md#远移及乘积真空)，置
$$
 \begin{gathered}
   \mathcal B_i=\mathcal R_i(D)\bar\otimes\mathcal R_i(F),\qquad
      o_i=\Omega_i\otimes\Omega_i,\quad
   \pi_{i,R}(A\otimes B)=A\,\alpha_{i,R}(B),\\
      \omega_{i,R}=\omega_i\circ\pi_{i,R},\qquad
      T_R^{ji}=\pi_{j,R}^{-1} E^{ji}\pi_{i,R}.
 \end{gathered}
$$
$\alpha_{i,R}$ 沿固定空间坐标轴平移 $R$，只取充分大的整数。由 (3) 这些映射对任意固定盘成立，扩大两盘时相容。由 (2)，$\omega_{j,R}T_R^{ji}=\omega_{i,R}$。对两场用同一份 $R\to\infty$ 的自由超滤。记 $P_i$ 为该超滤给出的[单场极限投影 (4)](../hitting/separate.md#能量紧性及极限投影)。有收缩 $W_{ji}:\mathcal K_i^{\otimes2}\to\mathcal K_j^{\otimes2}$ 及有界映射 $T^{ji}:\mathcal B_i\to\mathcal B_j$，满足
$$
 \boxed{\begin{aligned}
        T_R^{ji}(Z)&\longrightarrow T^{ji}(Z)
                                          &&\text{强星},\\
        T^{ji}(Z)o_j&=W_{ji} Z o_i,\qquad W_{ii}=P_i,\\
        W_{ji}^*&=W_{ij},\qquad W_{ij}W_{ji}=P_i .
 \end{aligned}}                                                     \tag{4}
$$

具体地，先在两盘的略大盘内对 $Z$ 作共同实时间平滑。由 (2)–(3) 及与平移相容，$T_R^{ji}(Z)$ 在目标两盘的共同时间平移下也有相同的范数连续模。用[分裂及正谱锥给出的预紧性](../hitting/separate.md#能量紧性及极限投影)即有目标乘积真空上的强极限。对一般 $Z$，由[真空态范数收敛 (3)](../hitting/separate.md#远移及乘积真空)和 Schwarz 不等式，
$$
       \limsup_R\|T_R^{ji}(Z)o_j\|^2
               \le\lim_R\omega_{i,R}(Z^*Z)=\|Zo_i\|^2 .
$$
因此可撤去平滑，得到 $W_{ji}$。任一对盘的乘积真空循环，扩大到共同盘保证各处的 $W_{ji}$ 一致。对伴随也有相同结论，由目标乘积真空的分离性，作用在其对易代数的真空像上即得强星收敛。

为核对后两式，分别用两个空间的乘积测试 $Z,B$。各固定盘上的算子一致有界，可在取极限前将乘积真空换成相应的 $\omega_{i,R}$。于是
$$
 \begin{aligned}
 \langle B o_j,W_{ji} Z o_i\rangle
    &=\lim_R\langle
            \Pi_j\pi_{j,R}(B)\Omega_j,\Pi_i\pi_{i,R}(Z)\Omega_i\rangle_{\mathcal X}\\
    &=\langle W_{ij} B o_j,Z o_i\rangle .
 \end{aligned}
$$
将左侧两槽都写成同一个 $W_{ji}$ 的像，在有限 $R$ 下两槽都由 (2) 化为 $\Pi_i$ 投影，故
$$
         \langle W_{ji} B o_i,W_{ji} Z o_i\rangle
                        =\langle P_i B o_i,P_i Z o_i\rangle
                   \qquad(B,Z\in\mathcal B_i).
$$
这证明 (4)。此后写 $W=W_{21}$。

还有两项相容性。第一，$W$ 交织两槽**各自独立**的保时向正共形群表示。事实上对每对盘，各自乘积代数的 Tomita 闭算子记为 $S_i$。由 (4) 在真空图核心上有 $S_2 W=W S_1$，由闭性在 $\operatorname{Dom}S_1$ 成立。$W^*$ 也满足反向等式。故在两空间直和上以 $W,W^*$ 作非对角块的有界自伴算子与 $S_1\oplus S_2$ 及其伴随对易，从而同模群对易。这给乘积模群的交织。再用[固定一盘改变另一盘](../hitting/separate.md#两槽的独立共形运动)的李代数论证，得独立作用。第二，$W$ 把两槽内任意一份第一色有界局域算子的左乘变为同一算子在目标的左乘。这由 (2) 的双侧模性质在有限 $R$ 就有，必要时取共同大盘。

## 从真空向量到局部乘积

记 $N_i=T^{ii}(\mathcal B_i)$。映射 $T^{ji}$ 保幺完全正，保持相应乘积真空，且由 (4) 与真空分离性有
$$
 T^{ij}T^{ji}=T^{ii},\qquad
 T^{ji}T^{ii}=T^{ji}=T^{jj}T^{ji}.
$$
因此 $T^{ii}$ 为条件期望。具体地，对其固定元 $L$，$T^{ii}(L^*L)-L^*L\ge0$ 且乘积真空期望为零，故相等。对 $L^*$ 同样成立，所以固定元在乘法域中。对 $L\in N_i$，由 (4) 有
$$
       \|T^{ji}(L)o_j\|=\|Lo_i\| .
$$
同一论证使 $L$ 在 $T^{ji}$ 的乘法域内。于是
$$
       W L = T^{21}(L) W\qquad(L\in N_1) .                           \tag{5}
$$
只须先在 $\mathcal B_1 o_1$ 的稠密向量上用乘法域恒等式。固定元也可作有界连续函数演算。

两场采用[横色两腿的非消失](../hitting/first.md#一个排除零投影的条件)，因而 $P_i$ 在 $\mathcal Y_i\otimes\mathcal Y_i$ 上为恒等。由[物理首层 (1)](low.md#结论)，各自两槽的 $h,h$ 能带是 $m_{X_i},m_{Y_i}$ 的二重张量积。在此带中，$P_i$ 固定 $X_i\otimes X_i$，消去另外两个异色基向量，见[单槽投影](../hitting/separate.md#两槽的独立共形运动)。$W$ 将第一色乘积真空词原样送到第二场，故也保持 $m_{X_i}\otimes m_{X_i}$。由独立共形交织及 (4)，只余
$$
               W|_{\mathcal Y_1\otimes\mathcal Y_1}
                         =\lambda\, V_Y\otimes V_Y,\qquad
                          |\lambda|=1 .                            \tag{6}
$$
这里用了单磁场空间是球心态的共形轨道闭线性包，见[最低层的轨道](../hitting/separate.md#最低层上的两种可能)。

取实 Gevrey 窗 $f,g$，支撑依次在两盘的开发展中。只在 $\mathcal H_i^{\otimes2}$ 上记自伴张量
$$
                        Z_i=Y_i(f)\otimes Y_i(g).
$$
用谱截断 $b_n(u)=\max(-n,\min(u,n))$，令 $Z_{1,n}$ 为 $b_n(Y_1(f))\otimes b_n(Y_1(g))$ 的各槽[局域物理提升](../fixed/lift.md#连通开区的单次压缩)。令
$$
      L_{1,n}=T^{11}(Z_{1,n}),\qquad
      L_{2,n}=T^{21}(Z_{1,n})=T^{21}(L_{1,n}).
$$
两列均自伴，由 (4)、(6) 得
$$
               L_{1,n}o_1\longrightarrow Z_1o_1,\qquad
               L_{2,n}o_2\longrightarrow\lambda Z_2o_2 .
                                                                    \tag{7}
$$
此处 $\lambda=\pm1$。选 $Z_2o_2\ne0$ 的一对窗，$Z_2o_2$ 也是第二场同式自伴截断的真空向量极限。故它与 $\lambda Z_2o_2$ 均被 $S_2$ 固定，由反线性知 $\lambda$ 为实。

现在 (7) 有如下作用在磁输入上的加强，$\lambda_1=1,\lambda_2=\lambda$，
$$
      e^{itL_{i,n}}v\longrightarrow
                    e^{it\lambda_i Z_i}v\qquad(v\in\mathcal H_i^{\otimes2}).
                                                                    \tag{8}
$$
在每一槽取与本盘开发展严格类空分离的一只小双锥。该处磁代数的有界算子取物理提升，记其张量为 $C$。由局域性 $C$ 与 $L_{i,n}$ 对易，限制至磁空间也同 $Z_i$ 强交换。因此 (7) 在每个 $Co_i$ 上成立。由[任意旁侧小球的图核心](../fixed/entire.md#任意旁侧小球的图核心)，各槽的旁侧磁代数真空像都是该槽场算子的图核心。它们的代数张量积是 $Z_i$ 的图核心。确实可先把两枚场的谱同时截到有界区间，在谱矩形内用有限张量和作二阶逼近，再对每个因子在各自图范数逼近。于是对 $\lambda_i Z_i\pm i$ 作用于核心所得的稠密输入，由预解式范数界得到 $L_{i,n}$ 相应预解式的强收敛。再由[有界连续函数演算](../stress/unitary.md)得 (8)。这个论证没有把真空向量的收敛直接当作全物理空间上无界算子的收敛。

## 约去辅助槽的偶矩

在第一槽取任意有限次序的实 Gevrey 窗词，第一色用 $X_i(f)\otimes1$，横色用 $Y_i(f)\otimes Y_i(g)$，第二槽的 $g$ 始终为同一枚实窗，选到 $\|Y_i(g)\Omega_i\|>0$。给每一项独立实参数取指数酉。由 (5) 及 (8)，$W$ 在乘积真空上交织整份有序酉积，第二场每个横色参数乘 $\lambda$。具体对横色项先用 $e^{itL_{i,n}}$，对第一色项直接用双侧模性质。两侧从真空起逐项放开 $n$，因为每项极限仍保持磁子空间且酉的范数为一。配对 $Wo_1=o_2$ 即得两边真空矩阵元相同。

从最右参数起逐次在零点微分。每一步作用于有限磁词向量的张量，均在下一项生成元的定义域内，见[磁词整向量](../fixed/entire.md#估计与结论)。不要求自伴张量 $Z_i$ 的真空为整向量。若横色出现 $k$ 次，结果为
$$
 \omega_1(\text{第一槽词})\,\omega_1(Y_1(g)^k)
              =\lambda^k\,\omega_2(\text{第一槽词})\,\omega_2(Y_2(g)^k).
$$
$k$ 为偶数时，辅助槽两份偶矩由内部换色和已知的第一色矩相等，并由非零二阶矩严格为正，故可以约去。$k$ 为奇数时两份第一槽矩各自为零。于是全部实时间磁词矩相同。由紧支 Gevrey 逼近和[有序时间解析延拓](../../os/field.md#重构与非退化性)，全部欧氏分离矩相同。局部可积二点幂及 Wick 支配排除对角额外质量，最后由矩确定性得到 (1)。
