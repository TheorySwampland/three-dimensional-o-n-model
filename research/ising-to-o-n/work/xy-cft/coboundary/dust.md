# 任意小的真磁标记与整密度

**研究推导，待复核。** 取三维最近邻零场自由 XY 在 $\beta_\chi$ 的任意盒单位磁场聚点 $P$。允许接触二点，不假定柱曲率、指数或单臂界。用复记号 $z=s^1+\mathrm i s^2$，写 $Z(f)$ 为以 $\bar f$ 配对的复磁场。下面把一小组正的真磁读数加到普通磁窗上，使一切有限维投影都能用近高斯的 Fourier 界。只在一份真场上取线性读数，没有加入独立噪声。

## 结论

任给有限个有界光滑紧支复窗 $g_1,\ldots,g_k$。在各自指定的任意非空开集 $O_\ell$ 中，可以构造非负标量磁窗 $u_\ell$，使
$$
        Y=(Z(g_\ell)+b_\ell Z(u_\ell))_{\ell=1}^k\in\mathbb C^k
$$
在任意固定非零实系数 $b_\ell$ 下满足
$$
 \boxed{\quad
    \left|\mathbb E_P [T^m e^{\mathrm i \xi\cdot Y}]\right|
       \le (C\sqrt{m+1})^m C
                    \exp\left(-c\,\frac{|\xi|^2}{\log(2+|\xi|)}\right).
          \quad}                                                    \tag{1}
$$
$\xi\in\mathbb R^{2k}$，$m\ge0$ 为整数。$T$ 可取任一固定有界紧支双窗的实磁化，或与这组标记的固定实线性组合。各常数对 $P$ 一致，允许 $g_\ell$ 在支撑和上界固定的族中变化，$b_\ell$ 在避开零的实紧集中变化。$u_\ell$ 的位置表完全固定，只有每个小窗的**标准差**取自所用的场。$Z(u_\ell)$ 作为光滑紧支磁窗序列的全矩极限定义，二次矩一致有界。$b_\ell$ 可任意小。

$Y$ 的密度在 $\mathbb C^{2k}$ 上整，在实空间每一点严格为正。额外插入一切固定磁矩或实指数仍有整密度。此处 $Y$ 各窗都有自己的标记。没有主张把 $b_\ell$ 送零后保留密度界，也没有要求原窗 $g_\ell$ 独立或不相交。

## 标记的构造

固定非负光滑函数 $h$，支在单位球，积分为一。写
$$
    h_{x,r}(y)=r^{-3}h((y-x)/r),\qquad
    \sigma_P(r)^2=\mathbb E_P [(\operatorname{Re} Z(h_{x,r}))^2],
          \qquad p_{x,r}=h_{x,r}/\sigma_P(r).
$$
由[滑动红外](../../infrared/scale.md#结论与临界点)及 $h$ 在小球有正下界，$\sigma_P(r)^2\gtrsim 1/r$，$0<r\le1$。确实在格步半径 $L$ 时小窗方差可比 $r^{-3} X_{\lfloor rL\rfloor}/X_L$，对固定 $r$ 取极限即可。记 $C(f,g)$ 为第一分量协方差。对支撑在固定有界区的非负窗，
$$
 \begin{aligned}
     C(p_{x,r},p_{y,s})&\lesssim \sqrt{rs}\,|x-y|^{-3}
                                  &&(|x-y|\ge4\max(r,s)),\\
     C(p_{x,r},g)&\lesssim\sqrt r\,\|g\|_\infty .
 \end{aligned}                                                       \tag{2}
$$
分别由位移测度在非零位移的点上盖及局部质量界得到，第二行容许接触。

在每个 $O_\ell$ 内取一只小球，使这些小球互不相交，闭包也互离。记
$$
          N_j=\lceil\exp(\exp(2^j))\rceil,\qquad
                 d_j=2^{-j/2},\qquad r_j=\gamma N_j^{-100}
                          \qquad(j\ge1).
$$
每个小球内用一条小线段安排间隔的子线段，第 $j$ 条长 $\asymp 2^{-j}$，与后面各段距离 $\gtrsim 2^{-j}$。在第 $j$ 条上等距放 $N_j$ 个中心 $x_{\ell j v}$，$\gamma>0$ 固定充分小。定义
$$
   u_{\ell j}=d_j N_j^{-1/2}
                \sum_{v=1}^{N_j}p_{x_{\ell j v},r_j},
              \qquad u_\ell=\sum_{j\ge1}u_{\ell j}.
$$
由 (2)，同一组 $j$ 的不同单位小窗协方差至多 $C N_j^{-90}$，$\|Z(u_{\ell j})\|_2\le C d_j$。配对上盖给全部固定阶的收敛，且任一固定实线性组合的 $2m$ 阶范数为 $O(\sqrt m)$。此外，记 $G$ 为所有普通窗绝对值之和，加上除 $(\ell,j)$ 以外的全部标记组，则
$$
                           C(u_{\ell j},G)\le C N_j^{-40}.          \tag{3}
$$
确实普通窗付 $C d_j\sqrt{N_j r_j}$。和其余组的距离至少 $c2^{-j}$，故再付 $C2^{3j}\sum_i d_i\sqrt{N_i r_i}$ 的因子即可。该项极小，是允许任意有号普通窗的原因。

## 一组里留下的小簇

先只取标记至有限的 $J$，再以真实原格磁窗逼近。每个 $J$ 固定后才取格距极限。[两色簇表示](cone.md#小盒平方量)给定振幅和两色连通分区 $\mathcal A$ 后，剩下独立公平符号。以下估计对固定 $j\le J$ 都在原格给出，概率和期望不等式取格距趋零的上极限。这样无须同时在一张连续场上构造无穷多条簇。

设 $R=|\xi|\ge2$，按单位方向 $\xi/R$ 取绝对值最大的一维坐标，属窗口 $\ell$ 的颜色 $a$。在该色的簇号 $i$ 上，写第 $(\ell,j)$ 组的第 $v$ 扇单位小窗读数为 $\sum_i t_{iv}\sigma_i$，其中 $t_{iv}\ge0$。简写 $N=N_j,d=d_j$，置
$$
 \begin{gathered}
     B_i=\frac d{\sqrt N}\sum_v t_{iv},\quad
     U=\frac1N\sum_{iv}t_{iv}^2,\quad
     D=\frac1N\sum_{i,v\ne v'}t_{iv}t_{iv'},\qquad
     H=\frac1{N^2}\sum_{iv}t_{iv}^4 .
 \end{gathered}
$$
$\mathbb E U\to1$，$\operatorname{Var}U\lesssim1/N$，$\mathbb E H\lesssim1/N$，$\mathbb E D\lesssim N^{-89}$。第一项为归一化，第二项由条件期望收缩及[四点跨组配对](../../os/cluster.md#结论)，第三项由小窗四次矩，第四项由小窗交叉协方差。于是
$$
       \sum_iB_i^2=d^2(U+D),\qquad
                 \max_i B_i^2\le d^2(\sqrt H+D).                    \tag{4}
$$
对单位方向的真总读数，在同一组符号上的系数是
$$
             A_i=\lambda B_i+F_i,\qquad
                0<c_0\le|\lambda|\le C_0 .
$$
这里 $\lambda$ 来自最大坐标和 $b_\ell$。其余有号系数的绝对值由 $C G$ 对同一簇的非负读数上盖。故 (3) 给 $\mathbb E\sum_i B_i |F_i|\le C N^{-40}$。另一色的全部符号无需控制。

除去概率至多 $C N^{-1/2}$ 的事件，有
$$
           U\ge1/2,\qquad D\le N^{-1/4},\qquad
            H\le N^{-1/2},\qquad
                \sum_i B_i|F_i|\le N^{-10}.
$$
舍去 $|F_i|>c_0 B_i/2$ 的簇只损 $O(N^{-10})$ 的 $B_i$ 平方和。对保留的簇，(4) 因此给
$$
             \sum_{\rm 留} A_i^2\ge c d_j^2,\qquad
                      \max_{\rm 留}|A_i|\le C d_j N_j^{-1/8}.        \tag{5}
$$
在 (5) 取 $j$ 最小使 $\exp(2^j)\ge R^2$。于是 $N_j\ge e^{R^2}$，$d_j^2\gtrsim 1/\log(2+R)$。当 $R$ 足够大，所有保留因子都在余弦的零频小区间。对任意常数 $c'>0$，合并例外概率得
$$
     \mathbb E \exp\left[-c'\sum_{\text{全部符号}}\sin^2(R A_i)\right]
               \le C\exp\left(-c\,R^2/\log(2+R)\right).             \tag{6}
$$
这里在全部符号上用各自的真系数，未用任一符号的近似分布。小 $R$ 由常数处理。

## 带权与正性

如[单层 Fourier 估计](cascade.md#单层的可积特征函数)，给定 $\mathcal A$ 后将 $T^m$ 展开为次数至多 $m$ 的符号多项式。对特征函数的至多 $m$ 次 Walsh 系数取平方和，等于独立 Bernoulli 变量的和至多 $m$ 的概率，成功率为 $\sin^2(R A_i)$。故 Cauchy 上盖为
$$
          \|T\|_{2m}^m e^{m/2}
            \left(\mathbb E\exp[-c'\sum_i\sin^2(RA_i)]\right)^{1/2}
$$
对 $m=0$ 首因子取一。先取格距极限，$T$ 的矩界由同色配对给出，再令 $J\to\infty$。这就证明 (1)。允许 $T$ 有任意固定数量的其它标记项，只须同一张表中取近似并保留矩界。实指数按幂展开，因 $(C\sqrt{m+1})^m/m!$ 可乘任意固定指数后求和，仍保有相同形式的衰减。Fourier 反演给整密度。

严格正性用[两批簇符号](../screen/density.md#随机条件密度的正性)。在原格的有限点表上，将两色全部簇各自独立公平地分入两批。给定分区、振幅和分批后两批贡献的条件律记为 $\rho_1,\rho_2$。任一批条件特征函数绝对值对分批平均时，符号因子成为 $(1+|\cos(RA_i)|)/2$，故 (6) 仍给同阶上盖。两批条件二次矩的总期望有界，因此随机概率测度对在弱拓扑下紧。先按 $J$ 固定取原格极限，再沿 $J\to\infty$ 取极限，有
$$
             \mathcal L_P(Y)=\mathbb E(\rho_1*\rho_2),\qquad
        \mathbb E|\widehat\rho_h(\xi)|
                  \le C\exp(-c|\xi|^2/\log(2+|\xi|)).
$$
平均等式对每个固定 $\xi$ 由特征函数的有界连续性得到。两批各自几乎处处有整密度，且实轴上各固定阶导数的上确界有有限期望。两份连续非负且非零的实解析密度的卷积处处正，因为两个正集都是开稠的。该卷积的期望按连续版本仍为 $Y$ 的密度，遂得所称正性。

标记也可替换为 $u_\ell$ 与其固定光滑像的正和，像与原组保持正距，密度权有界且光滑像在所用紧集双向 Lipschitz。只需在 (3) 加入像组的同类上盖，并用二点控制其二阶单位。特别允许在[反演保持的一只球](absolute.md)内取两只互换、闭包互离的小球后，对单一标记加上它的加权反演。为免把一般光滑像的二点比较当作假设，下段给出所用界。

设非负位移核在零点外径向递减，允许另有零点质量。径向递减由原格轴上单调性和连续极限的旋转不变性得到。某个光滑像窗相对其中心由 $C r^{-3}\mathbf1_{B(x,Cr)}/\sigma_P(r)$ 上盖。未除单位时的方差至多 $C r^{-3}$ 乘位移测度在 $B(0,2Cr)$ 的质量，原窗则至少是 $c r^{-3}$ 乘 $B(0,c r)$ 质量。由递减性两者可比，或由[滑动红外的固定倍数界](../../infrared/scale.md#结论与临界点)先在原格比较后取极限。因此光滑像组仍有一致的所需矩界。
