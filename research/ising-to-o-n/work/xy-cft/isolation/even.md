# 偶测试在满球报告下保留能量三半以下的全部层

**研究推导，待复核。** 在[满球预测](filled.md#结论)的同一共形场、标准柱曲率与 $1<2\Delta<3/2$ 下，若 $F$ 在真磁场和所读高表噪声同时变号时不变，则
$$
 \boxed{\quad
     \left\|\Pi F_s-\mathbb EF-
       \sum_{0<\lambda<3/2,j}s^\lambda p_{\lambda,j}(F) B_{\lambda,j}
           \right\|_2
       \le C s^{3/2}(1+\mathbf1_{\{3/2\in\mathrm{Spec}_{\rm even}\}}
                                 |\log s|)\|F\|_2 .
        \quad}                                                     \tag{1}
$$
$B_{\lambda,j}$ 由仅含真磁场的测试准备。在 $3/2$ 的投影为零时可删去对数。允许 $F_s$ 读高表标准高斯 $\zeta$，与所有低表噪声 $\xi$ 的相关矩阵范数至多 $Cs^\alpha$，$\alpha=3/2-\Delta$。特别由[偶谱初界](../stress/fusion.md#只假定共形子列时)有
$$
              \|\Pi F_s-\mathbb EF\|_2\le C s^{2\Delta}\|F\|_2 .      \tag{2}
$$
对任意给定的低表子记录，两份预测之差也有 (1)，只须把各 $B_{\lambda,j}$ 换成相应的投影差。若子记录不由磁报告生成，只要包含于 $\mathscr W$，同样成立。

## 两枚最近的 Hermite 坐标

先取有界真场偶读数，$\|F\|_2=1$，$[F]$ 在 $[0,3/2]$ 上的投影为零，故支在 $[\sigma,\infty)$，其中 $\sigma>3/2$。仍用[内侧分子](filled.md#先消去整个低带)的 $N$、$h$ 和外侧细分。按半径从小到大给各壳排序。最内 $[0,r_*)$ 与 $[r_*,2r_*)$ 合并，其半径记 $r_*$。分子的 Hermite 展开中无出现的坐标时按前文常数项处理，可得 $O(s^{\sigma-\epsilon})$。其余按最近壳 $r$ 及第二近壳 $t$ 分组。按重数计出现次数，所以允许 $t=r$。仅有一次时另记 $t=\infty$。

* 若 $t<64r$，同时将两壳增幅 $\sqrt3\,r^{-\alpha}$，其余保留坐标增幅 $\sqrt3$。按[壳上的高斯平均](filled.md#每一壳上的两个因子)，所选部分至少有两次增幅坐标，先作正交投影，再作高斯平均，付出 $r^{2\alpha}$。其余步骤完全相同，故除以 $h$ 后在真实二阶中上界为
  $$
                     C_\epsilon r^{2\alpha}(s/r)^{\sigma-\epsilon} .
  $$
  本页的上界均指外侧细分 $b\downarrow0$ 的上极限。任一 $r$ 只有固定种这类 $t$。对 $r>1/128$ 也可不再细分第二壳，直接用前文的单壳上界 $C_\epsilon s^{\sigma-\epsilon}$。

* 若 $t\ge64r$ 且有限，$r$ 壳只出现一次。令 $y^{(r)}$ 为该壳坐标，$M$ 如[一枚壳磁腿](oneleg.md)。该部分恰为
  $$
        Q_{r,t}=r^\alpha\,y^{(r)}\cdot
        \big\{\mathbb E[F_s M k_{m_{\ge t}}\mid\mathscr V]
                 -\mathbb E[F_s M k_{m_{\ge 2t}}\mid\mathscr V]\big\}.
  $$
  因为 $k_m$ 对单个坐标的一次 Hermite 系数正是 $m_i$。保留的远端信号及 $\mathscr V$ 只读 $B_{t/2}$ 外真磁场及独立噪声，可将 $F_s M$ 换为 $U$，即给定该真外部的条件平均。在花括号内按 $t$ 壳和更外面坐标作[同一个增幅](filled.md#每一壳上的两个因子)，仅需 $t$ 壳出现一次。逐坐标的四阶界可按平方和合并，因
  $$
             \|A\|_{L^4(\gamma;\ell^2)}
                     \le\left(\sum_i\|A_i\|_{4,\gamma}^2\right)^{1/2}.
  $$
  乘 $y^{(r)}$ 时该高斯仍独立，四阶只多固定常数。由[单腿传递 (2)](oneleg.md)，除以 $h$ 后真实二阶界为
  $$
         C_\epsilon r^\alpha t^\alpha(s/r)^{\sigma-\epsilon}
                                            (r/t)^\Delta .
  $$
  此处 $b\downarrow0$ 前所需的平方权只来自整内侧密度与 $t$ 壳的增幅，恰是该式允许的乘积。

* 若 $t=\infty$，$r\le1/128$，仅剩 $r^\alpha y^{(r)}\cdot\mathbb E[F_s M\mid\mathscr V]$，同一单腿估计取 $t=1/2$ 即可。

取 $\epsilon>0$ 使 $\sigma-\epsilon>3/2$。因 $2\alpha>3/2$，第一组的总和为 $O(s^{3/2})$。第二组先在 $t$ 上按 $t^{\alpha-\Delta}$ 求和，连同第三组只余
$$
            C_\epsilon\sum_r r^{\alpha+\Delta}(s/r)^{\sigma-\epsilon}
                    \le C s^{3/2}.
$$
这就得到了低带清零时的 (1)。仍按[相邻尺度准备](filled.md#恢复有限带)恢复全体偶测试，并可取二阶闭包。反号平均保证准备也是偶的。

## 噪声的一次项

令 $f=(f_i)$ 为只用单位球内真磁场的奇测试向量。需要
$$
 \left\|\mathbb E\!\left[\sum_i (\mathscr D_s f_i)\xi_i
                        \,\middle|\,\mathscr W\right]\right\|_2
                   \le C s^\Delta\|f\|_{L^2(\ell^2)} .               \tag{3}
$$
先按标签分两类。中心半径至少 $1/2$ 时，将预测端扩大到 $B_{1/4}$ 外真磁场、这些坐标的全部噪声和其余报告。这批噪声与其余资料独立，因此平方范数只须对各 $f_i$ 用[满球奇部估计](filled.md#结论)后相加。把 $1/4$ 作长度单位时窗的共同常数可扩大固定倍，必要时将其余报告细分。

其余坐标属于 $I$。若 $d>s$，可在分两类之前就把全部坐标细分，以归一的分片和实现原 $\xi_i$，同时等距拆分 $f_i$，不增其向量范数。外侧按原方法再作细分。以 $N_f$ 表用 $\mathscr D_s f$ 作测试的向量分子。插入一次噪声的标量分子恰为
$$
           \delta_\gamma N_f=\sum_i(y_i-\partial_{y_i})(N_f)_i ,
$$
因为 $(y_i-\partial_{y_i}) k_m=(y_i-m_i)k_m$。

首先假设所有 $[f_i]$ 的 $[0,\alpha]$ 投影都为零，证明 (3) 中的 $s^\Delta$ 可换为 $s^\alpha$。在[满球证明](filled.md#每一壳上的两个因子)中把每个保留坐标的公共增幅从 $\sqrt3$ 改为 $2\sqrt3$。撤回时除了原来的高斯平均，另留 $T_{1/2}$。则对每个向量函数 $A$，
$$
       \|\delta_\gamma T_{1/2}A\|_{2,\gamma}
                     \le C\|A\|_{L^2(\gamma;\ell^2)} .
$$
的确在次数 $n$ 到次数 $n+1$ 的块上 $\delta_\gamma$ 是梯度的伴随，范数 $\sqrt{n+1}$，乘 $2^{-n}$ 后有界。最后的 $T_{1/\sqrt3}$ 可换至 $\delta_\gamma$ 之后，损失 $\sqrt3$，于是仍有原来的四阶界。即使该槽最初未出现在某壳的分子中也可对它加高斯平均，此时向量分量作用前不依赖该槽。常数项同理。平方和合并后，原有的加权插值可逐个分量使用，于是所求的 $s^\alpha$ 界成立。

有限带仍用相邻尺度准备。对每个奇基向量取标量准备 $P$，乘任意固定单位向量 $u$，以 $f=u P$ 作比较。刚得的低带清零估计对 $u$ 一致，起始尺度用普通投影及 $\mathbb E|u\cdot \xi|^2=1$。于是每个 $\lambda<\alpha$ 的贡献至多 $C s^\lambda$，$\lambda=\alpha$ 至多 $C s^\alpha(1+|\log s|)$。一般向量测试的每个基向量系数在 $\ell^2$ 中至多 $\|f\|_{L^2(\ell^2)}$。由 $\lambda\ge\Delta$、$\alpha>\Delta$ 即得 (3)。

给定真场，按 $\zeta$ 的 Hermite 次数分解 $F_s$。常数项已经处理，二次及更高项由[共同噪声的收缩](filled.md#高低表可以共用噪声)至多 $C s^{2\alpha}\|F\|_2$。一次项的系数为奇测试向量，给定 $\xi$ 后先乘相关矩阵转为 $\xi$ 的一次式，向量范数至多 $C s^\alpha\|F\|_2$。再用 (3)，即得 $C s^{\alpha+\Delta}\|F\|_2$。完成 (1)。
