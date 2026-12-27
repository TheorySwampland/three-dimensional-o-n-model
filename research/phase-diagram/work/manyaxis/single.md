# 任意改权的单点相对熵之和只付真实二点阵

**研究推导，待复核。** 用原单元[一根反射轴的局部奇函数及其任意矩](../../../ising-to-o-n/work/continuity/observable.md#一根横轴上的奇函数)的有限图证明和[非负窗的 Lee–Yang 乘积](mean.md#单窗的四阶参数)。下面先在有限零场铁磁图上工作，允许 $N\ge2$、任意温度，图的最大度数与总入射边强有界。单点球面均匀概率为 $\sigma$。$G_{ij}=\mu(\omega_i\cdot\omega_j)$ 是**真实球面二点**。给非负有限支撑 $u_i$，令
$$
     \rho(u)=\|\operatorname{diag}(\sqrt u)\,G\,
                                  \operatorname{diag}(\sqrt u)\|_{\rm op}.
$$

## 结论

对任意改权 $\nu$，
$$
 \boxed{\qquad
                \sum_i u_i D(\nu_i\Vert\sigma)
                         \le C\,\rho(u)\,D(\nu\Vert\mu).
         \qquad}                                                    \tag{1}
$$
这里 $\nu_i$ 是该点**整根自旋**的边缘。常数只读 $N$ 和前述图局部上界。也可将 $\mu$ 换成其任意有限边缘，用密度比延拓即可。熵对偶给任意非负可测 $f_i$ 的乘积不等式
$$
       \mu\prod_i f_i(\omega_i)
                 \le\prod_i\|f_i\|_{L^{C\rho(u)/u_i}(\sigma)}       \tag{2}
$$
对 $u_i=0$ 用无穷范数。尤其对相对于原自旋的任意标签 $A$，
$\sum u_i I(\omega_i;A)\le C\rho(u) I(\omega;A)$。

三维最近邻、$m_*(\beta)=0$ 时，令
$$
             M=1/\max_i u_i,\qquad U=\sum_i u_i .
$$
在原平移不变态及充分大的偶周期上，点值红外界给
$$
 \rho(u)\le C\max_{i\in\operatorname{supp}u}
                \sum_j \frac{u_j}{1+|i-j|_\infty}
                \le C U^{2/3}M^{-1/3}.                             \tag{3}
$$
首步用正权 $\sqrt{u_i}$ 的 Schur 比较，末步在 $(UM)^{1/3}$ 截断。$u$ 支撑有限时由有限维边缘收敛将 (2) 传回全格，用熵对偶恢复 (1)。也可先让各 $f_i$ 连续非负再按单点可积性逼近。这里只用局部估计，若整个图的单点热浴不能在少量轮次内混合，(1) 仍然适用。

## 只需邻点的一份奇读数比较

对每点给一个 $h_i$，要求 $\sigma h_i=0$、$\sigma h_i^2\le1$，令
$$
              F_i(\omega)=\mu[h_i(\omega_i)\mid\omega_{\ne i}] .
$$
则 $|F_i|\le C$，仅依赖该点的邻居，对全体自旋作共同正交平均后为零。对任意实系数 $\lambda_i$，
$$
   \log\mu\exp\left(\sum_i\lambda_i F_i\right)
                \le C\sum_{ij}|\lambda_i \lambda_j| G_{ij}.        \tag{4}
$$
说明对一般有界边强图如何获得与最小边强无关的常数。固定一根内部反射轴 $T$，先取 $h_i$ 对此反射为奇。写 $r_j=|T_j|$，$\epsilon_j=\operatorname{sign} T_j$。可以直接将 $h_i(\omega_i)$ 对本点 $T_i$ 的符号展开为
$\epsilon_i h_i^*(\omega_i)$，其中 $h_i^*$ 不读符号。但 $h_i$ 不必有界，所以选择先对邻居做上述平滑，再用如下展开。

相对于 $\sigma$，单点核是
$$
     \exp\left(\sum_{j\sim i} J_{ij}\,s\cdot\omega_j\right)
                           \Big/\Phi_N\left(\left|\sum_{j\sim i}J_{ij}\omega_j\right|\right).
$$
$F_i$ 作为邻居变量的函数，其对任意不同邻居的 $T_j$ 的混合导数，绝对值至多 $C\prod_j J_{ij}$。因为这是有界实场的球面均值，每次微分只多一个有界坐标及归一化项，分量数、导数阶和总场都有上界，$h_i$ 的一阶绝对矩足够。逐位作差或平均，故将 $F_i$ 在邻居符号上 Walsh 展开时，只有奇子集 $A_i$，且相应系数绝对值至多
$C\prod_{j\in A_i} J_{ij}r_j$。

在任一 $2p$ 份读数的乘积中，根点可重复。给出反射轴外的全部坐标后，以 $A$ 表各所选奇子集的对称差，$B$ 表根点的奇重数集。$A\triangle B$ 的符号乘积恰是一批根点到邻点的边符号乘积。由铁磁 Ising 的 Griffiths 不等式，在所有用到的点的 $r\ge1/2$ 时，
$$
  \left(\prod_{\text{所用边 }ij} c J_{ij}\right)
       \langle\epsilon_A\rangle_r
    \le\langle\epsilon_{A\triangle B}\rangle_r
                         \langle\epsilon_A\rangle_r
    \le\langle\epsilon_B\rangle_r .
$$
因此每份 Walsh 系数中的小边强因子恰可支付这一步。去掉 $r\ge1/2$ 的条件时，先对原先无条件的非负项用 $\prod J_{ij}$ 上盖掉系数，剩余的 $\langle\epsilon_A\rangle_r$ 随各振幅非降。按[奇函数证明中的振幅提升](../../../ising-to-o-n/work/continuity/observable.md#一根横轴上的奇函数)，可先限制各用到的位置均有 $r\ge1/2$，只多 $C^{2p}$ 倍。再作上述比较并在每个根点乘回 $r$，得
$$
             \left|\mu\prod_{\alpha=1}^{2p} F_{i_\alpha}\right|
                         \le C^{2p}\mu\prod_{\alpha=1}^{2p}T_{i_\alpha}.
$$
Walsh 项数已包括在常数中。对一般 $h_i$，在所有点同时用同一个正交阵 $O$，将 $h_i-h_i\circ O$ 按至多 $N$ 个反射作望远镜求和。每一步的读数对相应的一根共同反射轴为奇，单点二阶范数至多二。用 $L^{2p}$ 三角式并对 $O$ 平均，按[任意权的同一分解](../../../ising-to-o-n/work/continuity/observable.md#任意权的矩界)，有
$$
       \left\|\sum_i\lambda_i F_i\right\|_{2p}
             \le C\left\|\sum_i |\lambda_i| T_i\right\|_{2p}
             \le C\sqrt{p\sum_{ij}|\lambda_i\lambda_j|G_{ij}} .
$$
末式由 Lee–Yang 的高斯矩母函数上界。因各读数中心化，先与独立副本作差再按偶次矩展开，即给 (4)。

## 先平滑每一个单点

设 $D=D(\nu\Vert\mu)<\infty$，记
$$
       \nu_i^*=\int\mu(\omega_i\in\cdot\mid\omega_{\ne i})\,d\nu .
$$
取图的一份有界色数的正常着色。给出任一色类以外的自旋，$\mu$ 在此色类上为乘积。熵链式、相对乘积的边缘熵之和上界及混合凸性给
$$
                    \sum_i D(\nu_i\Vert\nu_i^*)\le C D .           \tag{5}
$$
不要求同时更新全部点后仍然接近 $\nu$。

写 $d_i=\|d\nu_i^*/d\sigma-1\|_2$，它们有界。取 $h_i$ 为对应密度差除以 $d_i$，零时取零。则 $\nu F_i=d_i$。在 (4) 中用权 $u_i d_i$ 并优化一份共同实参数，得
$$
    \left(\sum_i u_i d_i^2\right)^2
       \le C D\sum_{ij}u_i d_i G_{ij}u_j d_j
       \le C D\,\rho(u)\sum_i u_i d_i^2 .
$$
最后熵变分给
$$
  D(\nu_i\Vert\sigma)\le 2D(\nu_i\Vert\nu_i^*)+
                \log\int (d\nu_i^*/d\sigma)^2\,d\sigma
           \le 2D(\nu_i\Vert\nu_i^*)+d_i^2 .
$$
结合 (5) 及 $\max_i u_i\le\rho(u)$，得到 (1)。

## 任意已钉扎的变化

取任意 $k$ 个位置 $D$，指定任意真实自旋。其余点的条件律相对原边缘的密度比至多 $e^{Ck}$，故由 (1)，
$$
   \boxed{\qquad
      \sum_{i\notin D}u_i\,\chi^2
           \big(\mu(\omega_i\in\cdot\mid\omega_D),\sigma\big)
                  \le C k\,\rho(u).
        \qquad}                                                     \tag{6}
$$
从熵换成 $\chi^2$ 用条件核相对 $\sigma$ 的一致密度上界。全格上只取 $S\setminus D$ 的边缘，条件密度比较仍成立。特别取 $u_i=1$ 于任意一批位置，三维零磁化点下，若相应的单点总变差都超过 $t>0$，则这批位置的总数至多 $C k^3 t^{-6}$。这是对**每份**钉值的空间数量限制，没有对 $k$ 点集合的直径作要求。
