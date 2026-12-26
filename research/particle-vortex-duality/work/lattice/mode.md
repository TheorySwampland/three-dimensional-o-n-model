# 一条平面波上的临界系数检验

**条件推导，研究结果待复核。** 在[单 Fourier 模式](bump.md#只检验二倍档)的同一 GG 选数上，本页证明一个带有确切常数的上界同时蕴含全部临界真空和带荷矩界以及二阶取等。机制是先在有限偶环面上保留**给定离散波矢**的精确响应，再穿过热力学和连续极限。若直接在该模式前用镜像小胞的三角不等式，会损失所需常数。

## 结论

设 $K_*=\pi^2 C_J/2$，$C_J=(16\pi^2 B_J)^{-1}$，为 XY 的临界单位流对应的横向系数。令
$$
                    \mathcal P_{L,\ell}(u)
                         =\limsup_N \mathcal P_{N,\ell}(u)
$$
按[原平面波压强](bump.md#只检验二倍档)读取。标记 $L$ 只为指出所选物理质量 $t_L$ 及其同列实现。$\ell=\ell_0 2^j,\ j\ge0$。假设
$$
 \boxed{\qquad
     \liminf_{\zeta\downarrow0}
       \limsup_{B\to\infty}\
         \sup_{L\ge\ell\ge B}
          \frac{\mathcal P_{L,\ell}(\zeta)}{\zeta^2}
                         \ \le\ \frac{\pi\sqrt2}{4}\, K_* .
       \qquad}                                                     \tag{1}
$$
取固定基线及层实现时只读 $\ell=L$ 的二倍档。

在[磁应力与纯单位点匹配](dominance.md#结论)的两侧输入下，用 (1) 替换该页的稀疏真空板及单窗方差上界，即得[临界全部联合匹配](fourpoint.md#一个数)。纯点幂界仍要使用，固定基线全部大长度匹配时已由[两份角的估计](twin.md#纯点的逐点上界)给出。只给 (1) 左端有限，也给带荷矩界，而且在上述纯点和磁应力条件下，左端必定不小于右端。本页没有证明 (1) 在真实模型成立。

## 有限环面各频率的次序

任一边长 $n$ 格步的偶立方 GG 环面，$Y=*F/g$，格步动量按面心计，$\Sigma^{(n)}$ 为真空协方差乘子。它不超过单位阵。对允许的 $p\in[-\pi,\pi]^3$，
$$
      \Sigma^{(n)}_{00}(p)
          \quad\text{在 }p_0=0\text{ 时沿第零轴取最大值，
           随 } |p_1|,\ |p_2|\text{ 分别不减}.                    \tag{2}
$$
后半句在任意 $p_0$ 成立。无限格版本见[零动量留数](../current/zone.md#各分量在原点以外的连续性)。这里给出所需的有限尺寸理由，以免先假定单个频率的极限。

沿一根轴取时间。固定每个站面上的 $\rho$、切向键角 $b$ 及水平面整数 $m$。端点单面因子取平方根分配。跨层键角为 $a$，跨层面整数为 $l$，按[原格作用](maxwell.md#有限环面和方向)，板转移核 $T$ 的两端耦合部分为
$$
      \int da\,
            \prod_z e^{\rho_z\rho'_z\cos a_z}
             \sum_{dl=m'-m}
               \exp\!\left[-\frac{\|b'-b-da+2\pi l\|^2}{2g^2}\right].
                                                                    \tag{3}
$$
$d$ 为横向差分，外积分为各站 $a_z$ 的圆周 Haar。该核给自伴非负转移。具体在同一整数上同调类任选 $m_*$，对每个 $m$ 选 $l_m$ 使 $dl_m=m-m_*$，令
$$
        B_m=b+2\pi l_m,\qquad
        \Lambda=\ker(d:\mathbb Z^{E_\perp}\to\mathbb Z^{P_\perp}).
$$
不同类间核为零。同类内 Gaussian 是对 $2\pi\Lambda$ 周期化后在 $B_{m'}-B_m-da$ 的值。它在 $\mathbb R^{E_\perp}/(2\pi\Lambda)$ 有非负 Fourier 权。可将 $\operatorname{span}\Lambda$ 和其正交补分开，分别用周期高斯级数和普通 Fourier 积分。

在每个频率，$a\mapsto da$ 是圆环群到该商群的同态。积分选出逐站的 $I_{|j|}(\rho_z\rho'_z)$，其非负幂级数给正核。余下相位正是两个端点的共轭乘积，故 (3) 非负定。回填端点因子后转移为 Hilbert–Schmidt，因周期高斯有界，端点水平 Maxwell 项控制整数尾，径向增长被四次势吸收。插入一次面强度的板也有同类界。真空配分为 $\operatorname{Tr} T^n$，保留全部绕数。

固定另外两轴的动量，把 $Y_0$ 在每层按其 Fourier 读数写成 $A$。以第零轴为时间时，$A$ 是站面乘子，距离 $j$ 的协方差为
$\operatorname{Tr}(T^{n-j}A^*T^jA)/\operatorname{Tr}T^n\ge0$，零时间频率即给最大值。可先截断站面乘子。以第一或第二轴为时间时，$A$ 插在两相邻站面间的转移核中。交换两端时跨层面反号，故反动量的插入是 $-A^*$。于 $1\le j\le n-1$ 的协方差为
$$
       -\frac1{\operatorname{Tr}T^n}
         \sum_{a,b}|A_{ab}|^2
                         \lambda_a^{j-1}\lambda_b^{n-j-1},
              \qquad \lambda_a,\lambda_b\ge0
$$
（若改变横向 Fourier 归一，两式同乘一个正常数）。零时项只给常量。

取 Fourier 实部即可，因为对角协方差为实偶。若 $\lambda_b>0$，令 $\lambda=\lambda_a/\lambda_b$。对时间动量 $t=2\pi j_0/n$，
$$
     \sum_{j=1}^{n-1}\lambda^{j-1}\cos jt
        =\frac{(1+\lambda^n)\cos t-\lambda-\lambda^{n-1}}
                    {1-2\lambda\cos t+\lambda^2}.
$$
按 $\cos t$ 求导，分子为 $(1-\lambda^2)(1-\lambda^n)\ge0$，分母为原分母平方。退化情况用原有限和连续性。乘回负号即得 (2)。

## 单一频率的下界

取 $q=(0,\pi\epsilon/\ell,\pi\epsilon/\ell)$。因 $P=n\epsilon$ 是 $2\ell$ 整倍数，这是允许动量；固定 $\ell$ 取 $N$ 足够大，$q,-q$ 不重合。按线积分归一，逐面系数为 $c_e\epsilon^{3/2}$ 乘物理窗。故
$$
      (\ell/P)^3\operatorname{Var}J_N(H_\ell)
                            =\tfrac12 \ell c_e^2\Sigma^{(n)}_{00}(q).
$$
实余弦平方的平均给 $1/2$，没有额外的星号倍数。由[任意实倾斜下的协方差下界 (4)](../gauge/duplicate.md#扇区与源)或反复对半，真空对数矩至少是方差的一半乘幅度平方。

在每个固定格距的层普通点先取 $P\to\infty$。将所有离散频率均匀计权，乘 $\Sigma^{(n)}_{00}$ 后是有界正测度，因每个固定位移的二点收敛，弱极限为无限体积乘子乘归一 Lebesgue 测度。由 (2)，指定 $q$ 的值至少为附近 $|p_j|\le|q_j|$（$j=1,2$）内部任意非负光滑权的加权平均，$p_0$ 可任取。固定权送极限，得
$$
       \mathcal P_{N,\ell}(\zeta)
               \ge \tfrac14 \ell c_e^2\zeta^2\,
                             \operatorname{av}\Sigma_{00}(p).
$$
单侧选择在平均后再传递，仍成立。也可每个固定 $\ell$ 直接取物理频率中离零、满足这两个严格横向上界的光滑权，用 $p=\epsilon p_{\rm phys}$ 换元。先送 $N$，由[连续乘子极限](../current/zone.md#沿任意长波尺度取极限)或紧支 Fourier 反演得相应连续平均。最后才把权向物理指定点压缩。规范侧的物理真磁通横向系数记为 $F_t(u)=c_e^2\int u^2/(u^2+M^2)\,d\rho_t(M)$，有
$$
        \boxed{\qquad \mathcal P_{L,\ell}(\zeta)
              \ge \frac{\zeta^2}4\,\ell F_{t_L}(\pi\sqrt2/\ell).
            \qquad}                                                \tag{4}
$$
这是有限环面单个模式的开销下界，未用有限体积离散值和极限乘子的逐点相等。

## 单个系数

若 (1) 的左端有限，取一个固定 $\zeta>0$ 使相应上极限有限，剩下有界尺度由 Maxwell 上界。遂可用[单模式板界](bump.md#只检验二倍档)取 $\eta=0$。按[磁应力判据](dominance.md#通量固定系数)，任一红外聚点的谱满足 $d\rho\ge\pi C_J\,dM$。也即其乘子 $F(u)\ge K_*u$，在任一正频率取等即得完整谱相同。

给定任一观察长度聚点，在不超过 $L$ 的最大二倍档取 $\ell$，再选子列使 $v_L=\pi\sqrt2 L/\ell\to v\in[\pi\sqrt2,2\pi\sqrt2]$。有
$$
                  \ell F_{t_L}(\pi\sqrt2/\ell)
                                     \longrightarrow\pi\sqrt2 F(v)/v .
$$
确实左边用的是观察尺度乘子 $L F_{t_L}(u/L)$ 在 $u=v_L$ 的值乘 $\pi\sqrt2/v_L$。其[带权谱收敛](dominance.md#真空谱)在正频率紧集给局部一致收敛。故 (4) 给 (1) 左端的必要下界，若有 (1) 即 $F(v)=K_*v$。应用[四点取等](fourpoint.md#一个数)完成证明。

此条件把单模式的对数压强置于观察长度极限之前。即使已知临界联合律匹配，仍须另控小振幅与长波压强的换序，才能从局部的临界方差反推 (1)。
