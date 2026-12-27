# 新出现的三次荷上真空振幅的共同首项

**研究推导，待复核。** 取三维最近邻自由 XY 在 $\beta_\chi$ 的一列伸缩不动磁场 $P_i\to P$，使用同一[跨场的有序包含](../cofinal/family.md#一个共同的嵌入)及自由超滤。**本页要求各行也不动。** 记 $\Omega_i$ 为各行物理真空。两孔图中 $\mathcal K_i=L^2(q_i)$，磁空间为 $\mathcal H_i$，$\Omega_i=\sqrt{k_i}$。不带下标时指极限场。若一枚非平凡 $G$ 荷 $\chi$ 在极限子群 $G_*$ 上平凡，按[极限磁谱](../copy/sector.md#结论)，有
$$
                    \mathcal K_\chi\subset\prod_{\mathscr U}\mathcal H_i .
$$
即此整荷在变化磁谱中出现，仍在极限场的磁空间以外。

## 共同尺度及其归一

每一枚这样的荷都占据[面上振幅分档 (1)](../pulse/packet.md#同一荷上的同一份尾)的一档，亦即存在 $t_i\to_{\mathscr U}\infty$ 使 $b_\chi(t)=1$。若此荷的底能 $d_\chi=3$，则能把 $t_i$ 定到相对误差 $o(1)$。记 $v_\chi$ 是[严格正单位底态](cone.md#结论)，写 $T_\chi$ 为其在两孔图的支撑。置
$$
          W_\chi=|B_1|^{-1}\int_{B_1}e^{z\cdot P}v_\chi\,d^3z
$$
与[保球测度](weight.md#积分与保测变换)相同，$P$ 在指数内指升算子。$W_\chi$ 在 $T_\chi$ 上严格正、有限，但不在二阶空间。则对每个 $h\in\mathcal K_\chi$ 的非负向量和任一份非负强代表 $h_i\in\mathcal K_i$，有
$$
   \boxed{\qquad
        [\,h_i\wedge c t_i\Omega_i\,]_{\mathscr U}
                    = h\wedge c W_\chi
                         \quad(0<c<\infty).
    \qquad}                                                         \tag{1}
$$
左边在 $L^2(q_i)$ 逐点取最小值，即将 $t_i\sqrt{k_i}$ 截到任意给定的正测试之下。等号是物理向量的强等号，不先在不同的 $q_i$ 之间指定逐样本耦合。所有向量、所有有限截幅共用同一列 $t_i$。

特别地，以下积分允许为正无穷，
$$
 \boxed{\quad
       \lim_{\mathscr U}t_i\langle h_i,\Omega_i\rangle
                     \ge\int_{T_\chi} h W_\chi\,dq .
 \quad}                                                             \tag{2}
$$
对每一给定 $h_i$ 可取 $0\le h_i'\le h_i$，使得 $[h_i']=h$ 且 (2) 对 $h_i'$ **取等**。在有限个测试上可用同一份截断规则。没有对任一未经截断的代表断言取等。

## 有限热迹使一档保留正质量

先不要求底能三。取 $L>d_\chi$ 离开端谱，按[完整物理带](../copy/physical.md#结论)及[磁谱商群 (2)](quotient.md#物理能带中的全部荷标)选 $w_i\in\mathcal H_i$，能量 $\le L$，$\|w_i\|_2=1$，$[w_i]=v_\chi$。在[磁球面共同芽](../oddgain/fixed.md#有限带在真球上的矩)上取真概率 $\mu_i$ 并记 $f_i=|w_i|$。这里 $w_i$ 已在概率坐标中，物理平面上的代表须乘以 $\Omega_i$。各行平面换球图保持绝对值和常数，跨场包含保持绝对值，见[同一底射线的全部能级](part.md#同一底射线的全部能级)。所以 $[f_i]=v_\chi$，且 $\|f_i\|_1\to_{\mathscr U}0$。

令 $K_i=2^{-D_i}$ 在磁空间作用，$D_i$ 为磁径向能量，则 $\operatorname{Tr}K_i\le C$ 一致，见[全荷热迹](../copy/purity.md)。有 $\langle f_i,K_i f_i\rangle\ge2^{-L}$。把 $f_i$ 按 $2^j\le f_i<2^{j+1}$ 分为 $f_{i,j}$。对 $j<k$，保正、保常数给
$$
            0\le\langle f_{i,j},K_i f_{i,k}\rangle
                      \le2^{j+1-k}\|f_{i,k}\|^2 .
$$
相隔超过 $N$ 档的贡献至多 $C2^{-N}$。其余由正算子的 Cauchy 不等式，至多
$$
      (2N+1)\sum_j\langle f_{i,j},K_i f_{i,j}\rangle
                \le (2N+1)\operatorname{Tr}K_i\,\sup_j\|f_{i,j}\|^2 .
$$
最后一步因非零块归一后正交。故有 $a_i=2^{j_i}$，在 $[a_i,2a_i)$ 保留至少 $c_L>0$ 的平方质量。一阶消失使 $a_i\to_{\mathscr U}\infty$。按[不动行的零一性](../pulse/packet.md#从逐行热步到整份物理荷)，$b_\chi(a)=1$。两个能保留正质量的尺度之比必有沿超滤的有限正上下界。

## 在这一档同时截取外删权

以下设 $d_\chi=3$。令 $u_i$ 为[真球面上的外删权](../oddgain/sphere.md)，并在其余几何用[交叉权及任意正隙三球](../oddgain/packing.md#可交叉使用的删边权)。对整数 $R\ge1$ 取
$$
        A_i(R)=\{a_i/R\le f_i\le Ra_i,\quad u_i\ge a_i/R^2\}.
$$
则
$$
     \mu_i(A_i(R))\le R^2/a_i^2,\qquad
     \lim_{R\to\infty}\lim_{\mathscr U}
                 \int_{A_i(R)^c}f_i^2\,d\mu_i=0 .                   \tag{3}
$$
只须说明第二式内增加的 $u_i$ 条件。以 $B_i$ 记振幅在所列范围内而 $u_i<a_i/R^2$ 的事件。用[外删权的检测 (1)](balance.md#两个方向的不等式)第二行，有
$$
 \begin{aligned}
     \|\mathbf1_{B_i}w_i\|_2^2
        &\le\|E_L(\mathbf1_{B_i}w_i)\|_2\\
        &\le(\epsilon+C_{L,\epsilon}/R)\|\mathbf1_{B_i}w_i\|_2 .
 \end{aligned}
$$
因为 $\mu_i(B_i)\le R^2/a_i^2$。先送 $R$ 再送 $\epsilon$ 即得。另用同一检测第一行及交叉权上盖，对每份固定的小 $c$ 有
$$
       \int_{A_i(R)} u_{c,i}\,d\mu_i\le C_{c,L} R/a_i,\qquad
       \int_{A_i(R)} v_{c,i}\,d\mu_i\le C_c R^2/a_i .
$$
首项用 $f_i\ge a_i/R$，末项用 $u_i\ge a_i/R^2$。故在一只母球与任意两只严格内互离子球上同时读 $A_i(R)$，三次命中的真概率至多 $C_R a_i^{-3}=o(a_i^{-2})$，常数可依赖这三球。只须先对有理几何使用。

## 每一枚底荷单独的体积饱和

将各行概率空间改用 $a_i^2\mu_i$，原来的向量相应除以 $a_i$。用[临界载体的分层表示](../oddgain/carrier.md#截在同一概率尺度)把支于 $A_i(R)$ 且一致有界的函数列所张闭空间写作 $L^2(S,\sigma)$。这是超积的闭序理想。按 (3)，其内有正单位向量 $v=[f_i/a_i]$，对应 $v_\chi$。每个固定层上 $v\ge1/R$，故 $v>0$ 几乎处处。这个序理想就是由 $v$ 生成的闭序理想，可先按 $Cv$ 截幅。它在全体磁有限能带闭包中的交**恰是** $\mathcal K_\chi$。确实有限带闭包是[一批完整物理荷](../copy/sector.md#结论)，识别保持绝对值。其中按 $Cv$ 逼近的向量正好是支在 $T_\chi$ 上的向量。

因此 $L^2(S,\sigma)$ 约化所有正热步 $s^D$ 及偏心球 $J_{z,s}$。对热步只须用 $s^Dv=s^3 v$ 和截幅。对偏心球及其伴随，它们在有限能带闭包上保持 $\mathcal K_\chi$。这是因该处作用由[保球群](../pulserow/escape.md#群作用)和正热步复合给出，各自与 $G$ 对易。再以 $Cv$ 截幅和保正性传到整个序理想。等价地可用[中心一阶导数](../oddgain/carrier.md#偏心球的嵌入)。

对每个固定 $R$，前节三次命中上界在 $a_i^2\mu_i$ 下趋零，故[子球不等式 (2)](../oddgain/carrier.md#母球只允许一个子球)给出 $\sum_j J_{z_j,s_j}1\le1$。这里 $1$ 由层指标递增读取。该理想中最低能量恰为三，单重，余谱有正空档。于是[体积饱和 (1)](../oddgain/volume.md)的证明逐项适用，得到
$$
   0<A=\int v\,d\sigma<\infty,\qquad
      \frac{A}{|B_1|}\int_{B_1}e^{z\cdot P}v\,d^3z=1
                                      \quad\sigma\text{ 几乎处处}.     \tag{4}
$$
其中 $Av$ 即该理想上 $1$ 的三次投影。应用这一论证没有把不同荷的代表任意拼在同一份稀有尺度上。

## 从截幅回到两孔真空

取 $t_i=a_i/A$。给定非负强代表 $h_i$，可先投到本行磁空间，因为该投影就是乘以 $\mathbf1_{\{k_i>0\}}$，不改变左边的最小值，也不改变极限向量。每行在磁概率图写 $h_i=H_i\Omega_i$，再搬到球面。改用 $a_i^2\mu_i$ 后，(1) 左侧对应
$$
                        [\,(H_i/a_i)\wedge(c/A)\,] .
$$
这正是 $L^2(S,\sigma)$ 上将 $h$ 截到常数 $c/A$。在分层表示上先对有界有限层验证，二阶收缩给一般情形。由 (4)，$1/A$ 是 $|B_1|^{-1}\int_{B_r}e^{z\cdot P}v\,d^3z$ 在 $r\uparrow1$ 时的单调极限。每个 $r<1$ 的积分都在 $\mathcal K_\chi$，在物理图正是定义 $W_\chi$ 的同一内截积分。两图间取最小值相容，再对固定 $h$ 用二阶支配送 $r\uparrow1$，证得 (1)。这还给出归一的唯一性。若另一列也满足 (1)，两列比值沿超滤取扩展实极限，以单调性比较所有截幅；因 $0<W_\chi<\infty$，只有比值一可行。

最后，对 $\delta>0$ 置
$$
               h_{i,\delta}=(h_i-\delta t_i\Omega_i)_+ .
$$
由 (1)，其强极限为 $h_\delta=(h-\delta W_\chi)_+$。直接逐点有
$$
 \begin{aligned}
       \lim_{\mathscr U}t_i\langle h_{i,\delta},\Omega_i\rangle
        &=\lim_{\mathscr U}\delta^{-1}
                      \langle h_{i,\delta},h_i-h_{i,\delta}\rangle\\
        &=\int h_\delta W_\chi\,dq .
 \end{aligned}
$$
由 $0\le h_{i,\delta}\le h_i$ 和单调收敛得 (2)。先取 $\delta$ 使 $h_\delta$ 任意接近 $h$，再对有限个测试同时沿精度取缓慢下降的 $\delta_i$，得所需 $h_i'$。即使原代表上界固定也可保持。对 $h$ 在本荷任一有限带时，(2) 的积分由[一阶上界 (4)](weight.md#各荷共用的一阶上界)有限。在任意 $h$ 上亦可先取 $W_\chi$ 有界的支撑分片。

所以对[真空振幅的位置检验 (5)](../pulse/orthant.md#两孔真空振幅的单侧位移)，在本页的行假设下，单个三次底荷的非负测试经上述共同截幅后给出同一比值，以 $1/t_i$ 作单位，以均匀球内积分 $W_\chi$ 作方向。没有由此确定不同荷的相对尺度，没有将这个尺度认作迹速度，也未将单档结论用于未伸缩不动的行。
