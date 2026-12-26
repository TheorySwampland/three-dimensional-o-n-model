# 一张小方窗与整个远端的双侧截断

**研究推导，待复核。** 取[端点条件信息](endpoint.md)的三维自由 XY，$A=Q_a$ 为内窗，$C=\Pi\setminus Q_{c_*}$ 为整个外部，$B=\Pi\setminus(A\cup C)$。用同页盒、端点及高度 $l=\lceil R^\beta\rceil=o(R)$。真平面空间按[平方根密度](../../ising-ii/plane.md#平面平方根态的局部实现)写成 $\mathcal H_A\otimes\mathcal H_B\otimes\mathcal H_C$，前两者为各自 Haar 概率上的 $L^2$，最后为平面律在 $C$ 上边缘的 $L^2$。在外部允许任意参考 Hilbert 空间 $\mathcal D$。不需带权压强假设。

## 结论

记 $T$ 为真平面一步正转移，$H=-\log T$。在 $P_M=\mathbf1_{\{H\le M/R\}}$ 上任取归一向量 $\psi$，可带上述参考空间，$M$ 任意固定。则存在同一真空间上的向量 $\psi_m$，有
$$
               \|\psi-\psi_m\|=o(1),\qquad
               \rho_m=\operatorname{Tr}_{\mathcal H_B}
                             |\psi_m\rangle\langle\psi_m| .
$$
对每个预定的 $c>0$，在 $\mathcal H_A$ 和 $\mathcal H_C\otimes\mathcal D$ 之间有
$$
  \boxed{\quad
     \left\|\rho_m-\sum_{i=1}^n f_i\otimes g_i\right\|_1\le e^{-cR},
       \qquad n+\sum_i\|f_i\|_1\|g_i\|_1\le e^{O_c(R)} .
  \quad}                                                             \tag{1}
$$
可改取 $n=e^{o(R)}$，使误差为 $e^{-b_R}$，$b_R=o(R)$ 可超过任何预先给定的次线性量。另有不限制秩的投影张量范数上界
$$
                  \|\rho_m\|_{S_1\widehat\otimes_\pi S_1}
                              \le e^{o(R)}.                           \tag{2}
$$
以下还将给出固定正指数误差时秩对指数率的依赖。所有小量一致于 $\psi,\mathcal D$。截断本身只在真空面附近厚 $O(l)$ 的时段中乘上两份经典指示，各自的空间支撑留有正比例空隙。

## 截断的向量误差

取 $\zeta=T^{-L}\psi$，$\vartheta(\sigma)=\|\zeta(\sigma)\|_{\mathcal D}$，这里按原 $\mathcal H=L^2(\pi)$ 表示。于是 $\|\vartheta\|_2\le e^{LM/R}$，且
$$
          Z_\vartheta=\|T^L\vartheta\|^2\ge\|T^L\zeta\|^2=1 .
$$
用[端点律](endpoint.md#端点与盒) $\nu$ 及[删边参考的好事件](endpoint.md#参考律也可删边) $m_A,m_C$。两道用于参考的切口均在 $\Sigma_2,\Sigma_3$ 之间，分别靠近自己的壁，相互间及与壁间的水平、竖直间隙分别为 $R,l$ 的固定正比例。置
$$
             \psi_m=\mathbb E_p[m_A m_C\zeta(\Pi_L)\mid\Pi].
$$
把误差平方展开为关于时间零的反射配对，取参考内积的绝对值，得
$$
                 \|\psi-\psi_m\|^2
                \le Z_\vartheta\,\nu\{m_A m_C=0\}=o(1).             \tag{3}
$$
$C$ 上的指示允许依赖该向量所选的 $\vartheta$，但实际读数只在表中所列 $X,Z,S$ 上。给定这两个指示后，同层不同空间区域的量子试验可以任意选择。

## 条件矩阵

以 $\Sigma^0=\Sigma_2,\Sigma^4=\Sigma_3$ 为两个端壳，在二者之间加三张同类完整壳 $\Sigma^1,\Sigma^2,\Sigma^3$，水平、竖直间隙各保留固定比例。以下上标指这里的五壳，省去盒半径及高度。对每一侧定义一份条件迹类矩阵 $R_A(\Sigma^0)$ 或 $R_C(\Sigma^4)$，外侧把参考空间也放在输出中。则
$$
       \rho_m= Z_\vartheta
             \int R_A(\Sigma^0)\otimes R_C(\Sigma^4)
                           \ d\nu(\Sigma^0,\ldots,\Sigma^4).           \tag{4}
$$
在各自的参考删边律 $q_A,q_C$ 下有
$$
       \int \|R_A\|_1\,dq_A\le e^{\lambda_R},
       \qquad \int \|R_C\|_1\,dq_C\le e^{\lambda_R},
                    \qquad \lambda_R=o(R).                           \tag{5}
$$

两侧的构造如下。把该侧 $X,Z,S$ 的变量记成 $x,z,s$，另一半壁在时间反射后记为 $s'$。零面未列入 $x,z$ 的部分记为 $y$。令 $dx$ 表示该侧 Hilbert 空间的底测度，内端取 Haar 概率，外端取 $\pi_C$。$z$ 始终有限。在相应 $q=q_A,q_C$ 下有
$$
               q(dx\,ds\,ds'\mid z)
                  =a_s(x)H_z(s,s')a_{s'}(x)\,dx\,ds\,ds'.           \tag{6}
$$
具体将两半振幅相乘。$a_s$ 是所看一侧的上半振幅，$H_z$ 是余下一侧的上下振幅在共同 $y$ 上的实内积。时间零面的横向键权各给一半，即采用平面密度的平方根。$H_z$ 是正半定且逐点非负的核。外侧实际插入向量时，把 $a_s(x)$ 再乘向量
$$
      c_s(x,z)=\mathbb E_q[
           \zeta(\Pi_L)/\vartheta(\Pi_L)\mid x,z,s],\qquad
                   \|c_s(x,z)\|\le 1 .                              \tag{7}
$$
分母为零处取零。内侧 $c_s=1$。外侧的 (7) 只用远端的上半条件积分，改成未删边的 $\nu$ 也相同，因为删边只在另一侧。

说明无穷图上的分解。先按完整平面给出条件，$p$ 在两半独立，端点权及删边因子也分两半。因而关于 $x,z,y,s,s'$ 的密度为 $a(x,z,y,s)a(x,z,y,s')$，取非负根。底测度均按上面的平面张量分解。严格正的有限盒条件密度和正则条件积分给出这些函数，零密度的整个截面可取零。读出完整壳之后，其内外条件独立。对内侧的 (6)，有限内盒振幅的 $x$ 依赖由 Gibbs 核直接给出；对外侧，则有限内盒中 $y$ 的条件密度正比于严格正的 $b_s(y,z)b_{s'}(y,z)$。这里的 $b$ 由内盒上半积分给出，保留参考中可能的内侧删边。故
$$
         \frac{a(x,z,y,s)}{b_s(y,z)}
         \frac{a(x,z,y,s')}{b_{s'}(y,z)}
$$
对几乎所有 $x,z,s,s'$ 与 $y$ 无关。两个非负函数的秩一外积相同即函数本身相同，于是上半亦可按两侧分别乘开。内侧情形同理，改对 $x$ 作这一步。端点向量的方向改动只通过 (7)，因为给出壳和外部零面后，上半外域与内域分开。由此也可一次对五壳作相同分解，有限环带的两半权在相邻壳上相配。此论证不要求在无穷多角的乘积 Haar 律下有密度。

现在固定 $z,s,s'$，作 $X$ 的切口。在分子中以
$$
   \left|m(x,z,s)a_s(x)c_s(x,z)\right\rangle
   \left\langle m(x,z,s')a_{s'}(x)c_{s'}(x,z)\right|
$$
代替原分母中的 $\int a_s(x)a_{s'}(x)\,dx$。在零分母情形取零。对于外侧，出现的两非零振幅均可取在 $x$ 的同一支撑上。事实上给定零面和远端权，有限个严格正时内点的条件密度相对 Haar 的比值受该有限点数的常数控制，故 $a_s(x)$ 的正性集模零集与 $s$ 无关。再将此比值对 $z$ 按给定完整壳的条件律平均，即为所述 $R$。切口只改 $X$ 的变量，故更改另一侧的权不改 $R$。对 (4) 先取两端乘积测试，在 $\psi_m$ 的两份条件积分中先给出五壳，再在两端分别按此式分裂零面变量。各层之间余下的积分是 $\nu$ 的五壳边缘。先用有限秩核，参考 Hilbert 空间也先作有限维压缩即可。

对 (5)，固定 $z$，把上半好事件用于 $a_s$。直接用[正核 Schur 估计 (4)–(5)](../energy/clip.md#正核估计)，参考取 $q(dx\mid z)$，积分底测度为 $dx$。因此两个截断向量的范数乘积按 $H_z(s,s')\,ds\,ds'$ 积分至多 $e^{\lambda_R}$，加入 (7) 只使该界更小。若 $a_s(x)$ 有零截面，只在 $q(dx\mid z)$ 的支撑上实施 Schur 不等式。$s,s'$ 是有限个角，固定格距下放在盒内的条件 Gibbs 密度严格正且上下有界，式中涉及的积分也可先作正截断再取极限。最后平均 $z$ 即得。

## 中间三道壳的核

在每一对相邻壳之间删一圈边，首末两次分别是 (5) 的参考。令 $\nu_i$ 是 $\nu$ 的第 $i$ 壳边缘，$u_i$ 为把该壳与外壳之间删边后所得壳边缘相对 $\nu_i$ 的密度，$v_i$ 为与内壳之间删边的相应密度。于是
$$
 \begin{aligned}
    k_i&=\frac{d\nu_{i,i+1}}
          {u_i\,d\nu_i\otimes v_{i+1}\,d\nu_{i+1}},
         &\quad\|k_i\|_\infty&\le e^{o(R)}             &&(0\le i<4),\\
    d\mu_i&=u_iv_i\,d\nu_i,
         &\mu_i(1)&\le e^{o(R)}                       &&(1\le i\le3).
 \end{aligned}                                                       \tag{8}
$$
首行是[端点重权的删边比较 (6)](endpoint.md#参考律也可删边)，记录改为这两壳，删边后独立。次行用[同一壳两侧权的乘积](../smoothing/collar.md#两次拆边的同点相乘)，以 $I,O$ 标记两圈删边，
$$
       \mu_i(1)=\frac{\mathbb E_\nu W_I W_O}
                         {(\mathbb E_\nu W_I)(\mathbb E_\nu W_O)} .
$$
分子用[局部正读数 (2)](endpoint.md#任意局部正读数)，照该页最后一节同时对两圈比较，至多为 $e^{o(R)}\mathbb E_p W_I W_O$。分母每个因子至少为 $e^{-o(R)}\mathbb E_p W_I$ 或 $e^{-o(R)}\mathbb E_p W_O$，只须在两张远时间端的记录上应用 $p$ 对删边图的正向比较，再以 $\vartheta(\Pi_{-L})\vartheta(\Pi_L)$ 测试。在 $p$ 下剩余的配分比同样用两圈间的删边比较，代价 $e^{o(R)}$，即证 (8)。

五壳按从内至外是 Markov 链，故 (4) 中的概率恰为
$$
       dq_A(\Sigma^0)\,dq_C(\Sigma^4)
              \prod_{i=0}^{3} k_i(\Sigma^i,\Sigma^{i+1})
                              \prod_{i=1}^3d\mu_i(\Sigma^i).
$$
先在两端用 (5) 积分，得到第一壳和第三壳上的迹类值函数 $F,G$，各自范数上确界至多 $e^{o(R)}$。故 (4) 绝对可积，(2) 亦成立，原乘积测试即可确定全联合偏迹。两中间核 $k_1,k_2$ 在三份 $\mu_i$ 上均为 Hilbert–Schmidt 算子，范数为 $e^{o(R)}$。其乘积 $K$ 的迹范数至多 $e^{o(R)}$。按奇异值从大到小展开
$K=\sum_i \sigma_i e_i\otimes \bar h_i$，忽略零项。于是
$$
 \rho_m= Z_\vartheta\sum_i \sigma_i
          \left(\int F e_i\,d\mu_1\right)\otimes
          \left(\int G \bar h_i\,d\mu_3\right).
$$
每个括号的迹范数至多 $e^{o(R)}$。截断至 $n$ 项时，余核的 Hilbert–Schmidt 范数至多 $e^{o(R)}/\sqrt n$。与 $F,G$ 作积分，联合迹范数余项仍至多
$$
                            n^{-1/2}e^{o(R)} .                       \tag{9}
$$
取 $n=\lceil e^{3cR}\rceil$ 即得 (1)，也证明了次线性的版本。该结论不直接对未截断的 $\psi$ 给出指数小误差，(3) 的代价须另计。

## 任意固定的秩幂

在 (9) 中可将 $1/2$ 换成任意预定的 $p>0$，且误差可按 (2) 的投影张量范数计算。保留同样的两个端壳和两道参考切口，在它们之间加足够多的同类盒壳。两次端部积分后，中间的核 $K$ 可取为 $m$ 份 Hilbert–Schmidt 核的乘积，$m>2p+2$ 固定，各自的范数仍是 $e^{o(R)}$。由奇异值乘积不等式，
$$
        \sigma_{m(j-1)+1}(K)
             \le \prod_{\alpha=1}^m \sigma_j(k_\alpha)
             \le e^{o(R)} j^{-m/2}.
$$
故 $\sum_{j>n}\sigma_j(K)\le e^{o(R)} n^{-p}$。两端的迹类值积分沿用 (9) 以前的估计，即得
$$
       \left\|\rho_m-\rho_m^{(n)}\right\|_{S_1\widehat\otimes_\pi S_1}
                    \le e^{o_p(R)} n^{-p},\qquad
                    \operatorname{rank}_\otimes\rho_m^{(n)}\le n .   \tag{10}
$$
这里 $\rho_m$ 的下标仍指两侧好事件，未随中间壳数改变。分离秩只计张量项数，不计每项自身的矩阵秩。
