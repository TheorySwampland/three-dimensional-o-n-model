# 强局域性和旋转的局部酉实现

沿用[能量界](energy.md)的假设与记号。以下推导待复核。取共同 Wightman 空间，正时间按欧氏第 $2$ 轴，$K=1+H$，$\mathcal D_\infty=\bigcap_{q\ge0}\operatorname{Dom} K^q$。

**定理。** 每个实分量的实紧支光滑时空涂抹在 $\mathcal D_\infty$ 本质自伴，酉群保持该域。支撑类空分离的任意两场强交换，包括流与磁场。对内部旋转，还可用一枚局部流的酉群对更小区域的全部磁场和流实现其作用。这些结论在**共同**空间内成立，不假定纯磁子空间已经包含所有流态。

## 从板读出实时间算子

记 $\pi_j=\mathbf1_{[j,j+1)}(H)$，$j\ge0$。由[能带相容的 $A_\Lambda$](energy.md#在能带上反演平均)，对任一实时间场 $A$ 定义各块
$$
 \pi_m T_A(f)\pi_n
   =\int_{\mathbb R}\pi_m e^{\mathrm i tH}
          A_\Lambda(f(t,\cdot)) e^{-\mathrm i tH}\pi_n\,dt ,
         \qquad \Lambda>\max(m,n)+1 .
$$
抽出 $e^{\mathrm i(m-n)t}$，余下两个时间指数在各自单位能带上的固定阶导数至多为一。由能量界及积分分部，对所有整数 $p$ 有
$$
         \|\pi_m T_A(f)\pi_n\|\le
       C_p(f)(1+m+n)^d(1+|m-n|)^{-p},
 \qquad d=1\ \text{或}\ 1/2                                          \tag{1}
$$
分别对应流或磁。常数由有限阶 Schwartz 半范数控制。按矩阵块的行列和，$T_A(f)$ 在 $\mathcal D_\infty$ 连续，且
$$
 \|K^q T_A(f)\psi\|+\|K^q[H,T_A(f)]\psi\|
        \le C_{q,f}\|K^{q+1}\psi\|.                                    \tag{2}
$$
对易子多付 $1+|m-n|$ 的因子而已。实测试给对称算子。

说明这些块与[同一次重构](reconstruction.md)的场相符。对时间支撑依次严格分离的欧氏测试，在每个槽两侧保留正宽空带，按真实次序读板。不同板可在连接处插入 $P_\Lambda$ 再取 $\Lambda\to\infty$，每板有界，故极限是原矩。用[能带表示 (6)](energy.md#在能带上反演平均)将各板展成时间积分与单槽块。按相邻时间差 $s_j$ 书写后，每个中间能带 $n_j$ 至少给 $e^{-n_j\Re s_j}$，余下每个实空间测试的系数至多多项式增长。故在 $\Re s_j>0$ 时对所有带正规收敛，联合全纯，且在实正时间复原原密度的空间配对。这里各槽的 Wick 因子按实时间分量事先乘入。

令 $s_j=\epsilon_j-\mathrm i(t_{j+1}-t_j)$，$\epsilon_j>0$。作任意固定词长的时间测试后，$\epsilon_j\downarrow0$ 时的边界值恰为用 $T_A$ 构造的真空矩。事实上在各带间插入的 $e^{-\epsilon_j H}$ 都是收缩。各槽按 (1) 的证明在自己的 $t_j$ 上积分分部，使每个能带跳量都有任意高次的衰减。首尾真空能量为零，每个中间带号至多为所有跳量绝对值之和，故足以支配多项式因子和全部带求和。这先适用于张量积测试，一般联合测试用相同的分部积分。由严格有序欧氏实切片上的解析唯一性，这些矩与重构的 Wightman 数据相同。

这些算子的多项式真空域稠密。若 $v$ 与所有这样的词正交，把首点至真空配对的那一端也留出正宽欧氏时间，等价于先将 $v$ 以 $e^{-sH}$ 正则化。正交性在此正则化后仍成立，因为词的闭张成在实时间平移下不变且约化 $H$。带和给与 $v$ 的全时间延拓，正首高度控制最左带号，内部正间隙控制其余带号。由零实时间边界值，延拓为零。也可以在时间差上作 Fourier 变换，谱支撑使正实间隙的值为该边界分布的 Laplace 变换。故 $v$ 与所有严格有序正时间准备正交。那些准备稠密，得 $v=0$。由此可在这一循环实现中工作。

多项式域在 $\mathcal D_\infty$ 的各图范数中同时稠密。给定向量先用支撑趋零的光滑实时间卷积作近似，再对固定卷积用普通 Hilbert 范数中的多项式逼近。卷积核的 Fourier 变换快速下降，使后一步在每个固定图范数成立。对单个多项式向量，卷积可用其实时间平移的有限和在图范数中逼近。按阶数对角即可。因此 [Wightman 局域性](reconstruction.md#公理与-wick-旋转)及[电荷交换子](charge.md#局部电荷)由 (2) 保留到 $\mathcal D_\infty$。

## 酉群和强交换

写 $T=T_A(f)$，$f$ 实。对 $q\ge1$，(2) 与 $[K^q,T]=\sum_{j=0}^{q-1} K^j[H,T]K^{q-1-j}$ 给
$$
                     \|[K^q,T]\psi\|\le C_q\|K^q\psi\|.
$$
令 $T_L=P_L T P_L$ 为有界自伴截断，$U_L(t)=e^{\mathrm i t T_L}$。导数和 Gronwall 给出
$$
                        \|K^q U_L(t)\psi\|\le e^{C_q |t|}\|K^q\psi\|.
$$
常数与 $L$ 无关，因为 $P_L$ 与 $K$ 交换。另有
$\|K^q(T-T_L)\psi\|\le C_q(1+L)^{-1}\|K^{q+2}\psi\|$，由输出和输入各去一个高能尾即可。Duhamel 公式给 $U_L(t)\psi$ 在每个图范数中局部一致 Cauchy，得保持 $\mathcal D_\infty$ 的强连续酉群 $U(t)$，在此域上
$$
           U'(t)=\mathrm i T U(t)=\mathrm i U(t)T .
$$
这里酉性由正负时间的强极限互逆。若 $T^*v=\pm\mathrm i v$，则 $\langle v,U(t)\psi\rangle$ 为 $e^{\pm t}$ 中某一项乘常数。对全部实 $t$ 有界迫使常数为零。因此亏格均零，$T$ 本质自伴。上述图稠密性也使多项式域成为其核心。

若另一实涂抹 $D$ 与 $T$ 支撑类空分离，则在 $\mathcal D_\infty$ 上 $[T,D]=0$。对 $U(-t)D U(t)\psi$ 求导，得 $D$ 与 $U(t)$ 在此域交换。该域是 $D$ 的核心，且被 $U(\pm t)$ 保持，故酉群与 $\overline D$ 的全部谱投影交换。再用谱定理即得强局域性。

## 电荷的局部酉实现

以流场涂抹的指数生成局部代数 $\mathcal A_j(O)$，以流和磁的指数生成 $\mathcal A(O)$。令 $O$ 为有界开区，$g$ 为积分一的实光滑紧支时间窗，$\chi$ 为实光滑紧支空间窗。在 $O$ 的空间投影附近取 $\chi=1$，且使 $\operatorname{supp}g\times\operatorname{supp}\nabla\chi$ 与 $\overline O$ 严格类空分离。若 $O_1$ 包含 $\operatorname{supp}g\times\operatorname{supp}\chi$，则
$$
 \boxed{\quad
 V(s)=e^{\mathrm i s\overline{Q_{\chi,g}}}\in\mathcal A_j(O_1),\qquad
 V(s) B V(s)^*=U_{\rm int}(s) B U_{\rm int}(s)^*
      \quad(B\in\mathcal A(O)).
 \quad}                                                               \tag{3}
$$
$U_{\rm int}$ 是共同真空空间的内部旋转。事实上，[局部交换子 (1)](charge.md#局部电荷)和本页的图范数微分给 $V(s) z(f) V(s)^*=e^{\mathrm i s}z(f)$，并固定 $j_M^\mu(f)$，$\operatorname{supp}f\subset O$。改写成实分量，闭包及谱演算给出生成酉的同样变换。最后由强闭包得 (3)。可取同心双锥的严格包含对，选足够薄的零时窗，并在两半径之间截断空间窗。

因此 $V(2\pi)$ 在内区代数的交换子代数中，$V(s)$ 对 $\mathcal A_j(O)$ 作用平凡。未由此断言 $V(2\pi)=1$ 或 $V(s)$ 保持真空。若 $\mathcal A_\Phi(O)$ 表示只用磁场生成的子代数，则这里只得到 $\mathcal A_j(O_1)\subset\mathcal A_\Phi(O_1')'$，其中空间上的撇号指类空补。要把流置于纯磁代数本身，还应指定共同表示并补足相应的局部对偶或生成性。
