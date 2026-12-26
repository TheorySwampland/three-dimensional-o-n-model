# 无散度速度下的格点刚性变分

**条件推导，待复核。** 取[离散旋度的非零纪录](vorticity.md#若两份慢变未收敛)，用同一列 $n$ 和 $Z_n=L+c_n M,\epsilon_n=d_n/w_D(n)$。取互异点列 $x_l$、颜色 $a_l$，记
$$
  y_l=[nx_l],\qquad x'_l=y_l/n,\qquad
  G_n=z(n)^{-m}E\prod_{l=1}^m s^{a_l}_{y_l},\qquad
  \mathcal F=\prod_l\Phi^{a_l}(x_l),\qquad
  \partial^{(n)}_l=n\nabla_{y_l}.
$$
$z(n)^2=E[s^1_0s^1_{ne_1}]$。对任意刚性速度 $v(x)=a+R x$，$R$ 反对称，利用[五次分类](axial.md)的 $V,A$，有
$$
 \boxed{\quad
    \frac1{\epsilon_n}\sum_l v(x_l)\cdot\partial^{(n)}_l G_n
    \longrightarrow
       -\int v(x)\cdot[V(x)\mathcal F]\,dx
       -\int (\operatorname{curl} v)\cdot[A(x)\mathcal F]\,dx .
 \quad}                                                             \tag{1}
$$
第一项在各磁点径向挖球，第二项绝对可积。收敛在互离紧集上一致。因为只用刚性速度，此式没有任何伸缩维数的修正项。

## 从全格的零和开始

取
$$
               \Psi_0(x)=\tfrac12 a\times x+\tfrac13(Rx)\times x ,
                  \qquad \operatorname{curl}\Psi_0=v .
$$
在每个 $x'_l$ 附近，改用以该点为心的同一势
$$
               \tfrac12 v(x'_l)\times u+\tfrac13 (Ru)\times u,
                                      \qquad u=x-x'_l .             \tag{2}
$$
两者之差为旋度零的一次以下多项式，故是至多二次多项式的梯度。取固定小的互离邻域，以光滑截断分别乘这些多项式，再用格步 $1/n$ 的中心差商作梯度后加到 $\Psi_0$ 上，得 $\Psi_n$。它在各中心小球内精确等于 (2)，因中心差商对二次多项式给精确导数。在互离紧集上这些势趋于同一构造的光滑极限 $\Psi$，且 $\operatorname{curl}\Psi=v$。全格有
$$
          z(n)^{-m}\sum_y n^2\Psi_n(y/n)\cdot
                  E[Z_n(y)\prod_l s^{a_l}_{y_l}]=0 .                \tag{3}
$$
紧支梯度项由离散旋度的散度零消去。对 $\Psi_0$，分部一次得 $n v$，再分部一次得反对称矩阵，恰与对称的 $U^{c_n}$ 收缩为零。

说明无穷远。对 $b\ge1$，取任意小 $\delta>0$，有
$$
           m_{\lfloor b/C\rfloor}(Z_n)
                 \le C_\delta d_n b^{-5}
                                  \max(b/n,n/b)^\delta              \tag{4}
$$
用于一切足够大的 $b$，$C$ 为任意固定大常数，$C_\delta$ 可依赖它。用[双向纪录的选取](vorticity.md#若两份慢变未收敛)，在相邻二幂间望远镜求和 $|c_{2j}-c_j|w_F(2j)\le C d_j$，允许 $b$ 在 $n$ 任一侧，慢变比值和纪录比值都只付任意小幂，再用相邻二幂预测上盖。此处与[四次情形](balance.md#纪录上的全尺度上盖)相同。按[两端有号预测](../channel/collar.md)在 $|y|\asymp b\gg n$ 再付 $(n/b)^{2\sigma}$，故 (3) 除以 $d_n$ 后，每个二幂环代价至多 $C(n/b)^{2\sigma-\delta}$。$U^{c_n}$ 未除 $d_n$ 时有 $O_n(b^{-3+\delta})$ 的预测和同一双端增益，因此给 $\Psi_0$ 加远截断再作两次分部后，碰到截断梯度的项也趋零。

## 只有一次势读到平移

用[无散度通量 (3)](vorticity.md#平移通量取无散度的截断)的径向窗 $\chi$ 隔出半径 $\alpha n$ 的每个小球，$\alpha>0$ 足够小，截断支撑在 (2) 生效处。按 $b=\alpha n,\alpha n/2,\ldots$ 作逐环分解，最后留固定格数底球。以 $f_b$ 表该环上的径向窗差。暂将磁点移至原点。

一次势给出的内部向量，按方向 $j$ 编号，是
$$
          H_{b,j}=\sum_y f_b(y)\tfrac12(e_j\times y)\cdot
                                                  Z_n(y)s_0 .
$$
它按空间极向量变换。在 $C_1 b$ 的预测至多为 $C d_n z(b)b^{-1}(n/b)^\delta$，由 (4) 在 $y,0$ 分别预测，体积付 $C b^3$，势付 $C b$。按[一阶定标](dipole.md)换为 $\lambda^\partial(H_b)\nabla_j s_0$。在 (3) 还须乘 $n v(x'_l)$，故归一后误差至多 $C d_n(b/n)^{\eta-\delta}$，其中 $\eta$ 是一阶定标幂隙。主项按环相加恰为
$$
                    -P_{\alpha n}(c_n)
                             v(x'_l)\cdot\partial_l^{(n)} G_n .
$$

二次势只把上述预测中的 $b^{-1}$ 改为一。其[零阶系数](magnetic.md)是反对称矩阵 $R$ 上的立方不变线性式，恒为零。因此仍有同一形式的误差，$\eta$ 可用两种定标幂隙的最小值。在固定格数底球用 $1/d_n=n^{o(1)}$ 和 $c_n=n^{o(1)}$ 吸收到 $(n/b)^\delta$ 即可。取 $\delta$ 足够小，内侧误差和为 $O(d_n\alpha^{\eta'})$，某个 $\eta'>0$。

(3) 的外区除 $d_n$ 后，按分离极限和无穷远上界，对固定 $\alpha$ 趋于
$$
           \int\!\left(1-\sum_l\chi((x-x_l)/\alpha)\right)
                                   \Psi(x)\cdot[W(x)\mathcal F]\,dx .
$$
因 $P_{\alpha n}(c_n)/w_D(n)\to-1$，由 (3) 可知 (1) 左侧趋于此积分在 $\alpha\downarrow0$ 后的负值。更确切地，固定每个 $\alpha$ 时，左侧与相应负积分的差的上极限为 $O(\alpha^{\eta'})$，因而这些积分有共同极限。将 $x'_l$ 改为 $x_l$ 只付 $O(1/(n\epsilon_n))$。以上在紧集上都可通过取任一位置列并抽收敛子列得到一致性。

## 撤去向量势

用[五次分类](axial.md)在外区写 $W_{\rm vis}=\operatorname{curl}(V+\operatorname{curl}A)$。先移一次旋度，在没有碰到截断处得到 $v\cdot (V+\operatorname{curl} A)$。再在含 $A$ 的项移一次得到 $(\operatorname{curl}v)\cdot A$。无穷远处 $V,A$ 的配对分别为 $O(|x|^{-8}),O(|x|^{-6})$，导数多一个衰减幂。

在每个磁点附近用[低能奇标量展开 (5)](curl.md#磁点附近的积分)。以 $r$ 为到该点的距离，$\omega$ 为径向单位向量。$V$ 的各个主项为标量倍数的 $\omega$，故与 $\nabla\chi\times\Psi$ 的配对逐点为零，余项为 $O(r^{-3+\zeta})$，$\Psi=O(r)$，截断壳费用 $O(\alpha^\zeta)$。$A$ 的同类主项是纯径向场，旋度恒为零；因此在 $\nabla\chi\times\Psi$ 与 $\operatorname{curl} A$ 的配对中只用 $A$ 的 $O(r^{-2+\zeta})$ 余项。可将旋度移回到整个壳测试，费用仍是 $O(\alpha^\zeta)$。最后 $\nabla\chi\times v$ 和 $A$ 的配对也消去径向主项，余项同样趋零。这证明 (1)。

## 只余磁不可见方向

对常速度，(1) 左侧为零的极限由共同格平移不变性与二阶差商给出。对 $v(x)=Rx$，(1) 右侧沿同一转动轨道不变，因 $V,A$ 按实际保向转动都是向量。按[转动一周](curl.md#转动一周)，格点多线性插值的角导数和 (1) 左侧只差 $o(1)$，故一周积分也强迫右侧为零。

于是先有 $\int[V\mathcal F]=0$。对磁点表作一次反演再换元，就得到所有特殊共形速度及它们平移后的积分也为零，即
$$
                   \int u(x)\cdot [V(x)\mathcal F]\,dx=0
                              \quad\text{对全部共形 Killing 速度 }u .
$$
从 (1) 的转动等式又得 $\int[A\mathcal F]=0$。第二次用反演，$A$ 的能量恰好消掉体积权，故与矩阵核 $1-2\widehat x\widehat x^t$ 的卷积为零，因非零频率处可逆，得 $A=0$。这两步包括挖球规定与变换的细节见[常向量的变换轨道](curl.md#常向量的变换轨道)。

现在用[齐次 Poisson 匹配单环](../separated/palm.md#从单环取得此版本)，则由[平移完整有限表](primary.md)得 $V=0$。因而有以下结论。

> 三维 $\beta_\chi$ 自由 XY，若有非零全格距共形磁场、$1/2<\Delta<1$、$B>0$、标准柱曲率界及齐次 Poisson 匹配单环，则除非[点插入空间](../stress/tower.md)中存在非零的**磁不可见五次轴向量**，两类固定应力模板的慢变 $w_D,w_F$ 都有正常数极限。这里无需排除能量三的标量，也无需假设磁场极限有收敛速率。

例如再加[镜像空盒的补盘条件 (4)](affinity.md#一项足够的条件)，或同页 (5) 的整面密度一致可积，就给出两个正常数。上述补盘条件仍待在原格证明。对指定的一圈读数，还要分别检验它们在[基准模板上的系数](../stress/dual.md)是否严格为正。
