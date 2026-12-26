# 有间隔的量子边缘双向一致绝对连续

**研究推导，待复核。** 取三维零场自由 XY 的 $\beta_\chi$ 和[带权压强条件](../action/direct.md#几何与参数) $\mathcal P_R=O(1)$。令 $F\Subset W$ 为固定有界坐标矩形，$A$ 为 $F$ 上的真实量子因子，$B$ 支于 $W^c$ 的一份固定物理有界区域。记同一真空的原格边缘为 $\omega_A,\omega_B,\omega_{AB}$，均依赖 $R$。以下的量子测试允许在 $AB$ 上任意纠缠。

## 结论

令
$$
           \rho_R=\omega_{AB},\qquad
           \sigma_R=\omega_A\otimes\omega_B.
$$
则对两种顺序 $(\xi,\zeta)=(\rho,\sigma),(\sigma,\rho)$ 都有
$$
  \boxed{\qquad
          \lim_{M\to\infty}\limsup_{R\to\infty}
                      \operatorname{Tr}(\xi_R-M\zeta_R)_+=0 .
        \qquad}                                                       \tag{1}
$$
等价地，逐格任一列正收缩在两种态下的期望同时趋零或同时不趋零。这里对任何一条子列都可使用。第一侧还可以只读 $F$ 中的任意子集。对任意固定数目的两两严格分离有界坐标矩形及各自的子集，联合态与各单体边缘之积也有 (1)。常数不必在间隔趋零时一致。

从联合态到边缘乘积的支配直接由[量子互信息上界 (9)](../action/direct.md#低能向量的正乘积支配)得到。用 $P=\mathbf1_{\rho_R>M\sigma_R}$ 作二元测量，有
$$
      \operatorname{Tr}P\rho_R \log M
           \le I_\omega(A:B)+\log 2 ,
$$

其中投影取差矩阵的正谱。反向涉及真空的小谱尾，不由该互信息上界单独推出。

## 反向

取任意子列上的自由超滤，$Z$ 为 $AB$ 上一列正收缩，满足 $\lim_{\mathscr U}\rho_R(Z)=0$。在[全部有限物理能量空间](duality.md#全部有限能量)中取单次压缩 $b(Z)$。因其为正，有 $b(Z)\Omega=0$。两区的并有界，故
$$
                         b(Z)|_{\mathcal K_{\rm loc}}=0 ,           \tag{2}
$$
其中 $\mathcal K_{\rm loc}$ 为[真空生成部分](reset.md#真空生成的部分)。确实，取包含两区的大矩形，再略扩大一次。外部全部有界支撑压缩都与 $b(Z)$ 对易；外部制备作用真空稠密于该部分，见同页 (1) 的证明。

记 $M,N$ 为 $A,B$ 各自的压缩生成代数，$\pi$ 为[分离的正规乘积表示](transport.md#结论)。由[任意联合读数的还原](transport.md#任意联合读数)，存在同一个 $0\le z\le1$ 属于 $M\bar\otimes N$，使
$$
       b(Z)=\pi(z),\qquad
       \lim_{\mathscr U}\sigma_R(Z)
                      =(\omega|_M\bar\otimes\omega|_N)(z).
$$
第一式用真空及有限物理带的联合核分解；第二式直接在两侧 Hilbert–Schmidt 超积上用真空边缘的乘积泛函。

须注意 (2) 只在真空生成部分。为此在[共同复时间 (7)](transport.md#共同复时间)中取两个端点均为 $\Omega$，位移 $x=0$。实现小实时间的酉 $V(t,0)$ 保持 $\mathcal K_{\rm loc}$，因为它将全部有限物理能量闭包送入自身，其压缩来自物理有界支撑算子列。故矩阵元
$$
                    \langle\Omega,V(t,0)b(Z)V(t,0)^*\Omega\rangle
$$
在一段实时间内为零。共同解析延拓遂在整个下半平面为零。令时间为 $-iu$，再令 $u\to\infty$，由[真空乘积态的范数极限](reset.md#两侧真空乘积态的正规延拓)，恰得
$(\omega|_M\bar\otimes\omega|_N)(z)=0$。
因此 $\lim_{\mathscr U}\sigma_R(Z)=0$。也可用[两侧都取真空生成部分后的忠实乘积](../intersect/annulus.md#真空生成空间上的正宽交叠)直接完成这一步。

若反向的 (1) 失败，可取 $M_j\to\infty$ 和一条子列，使 $\sigma_R-M_j\rho_R$ 的正部有固定正的迹下界。取相应正谱投影，即与刚证的零值传递矛盾。

对多片先将第一片和其余片合成的区域比较，再对其余片递归使用。两侧同时张量一份相同的态不改变正部迹。支配的传递用
$$
   \operatorname{Tr}(\rho-MN\tau)_+
     \le\operatorname{Tr}(\rho-M\sigma)_+
                 +M\operatorname{Tr}(\sigma-N\tau)_+ ,
$$
先固定 $M$ 再选 $N$。限制到子区时直接限制正收缩。

## 原格支撑投影

仍取同一自由超滤。在整个 Hilbert 超积中记
$$
      q_D=P_{\mathcal E(D^c)},\qquad
      \mathcal E(G)=\overline{\{[X]\Omega:\operatorname{supp}X\subset G\}}
$$
为[空环闭空间](buffer.md#两个闭空间)的复投影。等价地，$q_D$ 是 $\Omega$ 在真实 $D$ 上有界算子列生成代数的支撑投影。确实对易代数由补因子上的列生成，按[左右作用的交换子](../energy/product.md#左右作用的交换子)的同一有限表纯化即可。此处两边的格点 Hilbert 空间不必相同。

(1) 给出 $q_{A\cup B}$ 的向量判别。对任一有界向量列 $u_R$，以 $\lambda_R$ 表 $|u_R\rangle\langle u_R|$ 在 $AB$ 上的部分迹，则
$$
 \begin{aligned}
      q_{A\cup B}[u_R]=[u_R]
        &\ \Longleftrightarrow\
       \inf_{M<\infty}\lim_{\mathscr U}
                     \operatorname{Tr}(\lambda_R-M\rho_R)_+=0\\
        &\ \Longleftrightarrow\
       \inf_{M<\infty}\lim_{\mathscr U}
                     \operatorname{Tr}(\lambda_R-M\sigma_R)_+=0 .
 \end{aligned}                                                       \tag{3}
$$
第一步的一向由补因子上范数至多 $\sqrt M$ 的算子作用真空后，边缘由 $M\rho_R$ 支配。反向按[带代价的纯化](paid.md#带代价的边缘与纯化)，正部迹的平方根就是足够的向量误差，输出环境可以用 $u_R$ 自身的纯化一侧。第二步用传递不等式。

(3) 不宜只看两份单侧。即使对乘积参考态，若两侧都是 $n$ 维均匀态，最大纠缠向量的两侧边缘恰为参考边缘，在其本身的秩一投影上读数却是一，乘积参考只给 $n^{-2}$。这只是一般张量积的例子，没有在 XY 上构造这种向量。

## 内外互补闭包的交

另有一个**无压强条件**的投影公式。取矩形 $F\Subset W$，取
$$
             d=P_{\mathcal E_+(F)},\qquad e=P_{\mathcal E(W^c)} .
$$
则
$$
                 \boxed{\qquad
                       ed=de=pd=dp .
                        \qquad}                                    \tag{4}
$$
这里 $W^c$ 是整个无穷补因子，$p$ 投到 $\mathcal K_{\rm loc}$。首先 $p\le e$。可用[真空生成空间](reset.md#真空生成的部分)中的远置窗口稠密性，令其所在的半面与 $W$ 正离，半面中每一份有界矩形读数的压缩作用真空后均属于 $\mathcal E(W^c)$，因为可在略放大的矩形内同时纯化。因此这些向量的闭线性包给所称包含。又由[空环投影 (1) 的前半](buffer.md#两个闭空间)有 $[p,d]=0$。对两闭空间中的向量 $u\in\operatorname{ran}d,\ v\in\operatorname{ran}e$，由[分离的同层乘法](duality.md#全部有限能量)得
$\langle u,v\rangle=\langle p u,v\rangle$，故 $ed=pd$。取伴随即得 (4)。
