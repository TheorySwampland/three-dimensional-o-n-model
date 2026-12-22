# 用全部场源桥直接读出一份大场下的余图

**研究推导，待复核。** 固定 $N\ge3$，采用 [W 和可积纪录](variance.md)，$f\ge0$ 光滑紧支，$G(f,f)=1$。给两块 $A,B$ 内的轴加场 $t X_f+s Z_f$，$1\le d=\dim A<N$。先热力学、格距，再送 $t\to\infty$，$s\ge0$ 可以恒为零、保持有界或任意增长。给定原始振幅 $r$，在 $A$ 角图中抽出[全部场源桥](../rotation/poisson.md#真实的源桥) $\mathcal C$，剩余表 $a=r-\sum_{\gamma\in\mathcal C}T^\gamma$。在 $a$ 上以无场 $A$ 图读真实自旋 $\widetilde X$。帽表示给定 $r$ 的条件积分。

[两份大场下的条件分解](separate.md)中公式 (1)、(2) **只需要第一块有大场**。以下给一个不比较两份条件均值的证明。证明也给余图指定路径的联合公式。

## 从整簇中抽有限条

固定 $j\ge1$。取有界路径读数 $F(\gamma_1,\ldots,\gamma_j)$，允许各端分别乘有界连续函数、各桥以不同光滑紧支实窗读时间，再取有界连续函数。也允许端窗从 $f$ 换成 $|h|\le C f$ 的光滑窗，在端点乘 $h/f$，零分母处取零。每条桥方向独立均分。用 $\mathcal B$ 表[参考段](../polar/jordan.md#参考段及相互奇异)的 $f,f$ 概率律，已含 $\alpha$ 时钟。令 $\mu=t^2/2$，定义
$$
             U_F=\mu^{-j}
                     \sum_{\gamma_1,\ldots,\gamma_j\in\mathcal C}^*
                                     F(\gamma_1,\ldots,\gamma_j)
$$
为有序、互异的抽取。则
$$
         U_F\longrightarrow \mathcal B^{\otimes j}(F)
                      \quad\text{于全部固定有限次范数}.             \tag{1}
$$

事实上，取期望后按[指定编号](../rotation/poisson.md#按一条指定路径取样)去掉 $\mu^j$，剩余场端重新求和，得到 $A$ 图上 $j$ 条不接场的普通桥。不保留 $r$ 时卷积恢复整图。两个块的场有共同形状，故旋转到总场 $\sqrt{t^2+s^2}$，按[任意多条实际时间](positive.md#结论)逐条投掉，得到所称期望极限。传到上述有界连续读数时用多元非负时间的 Laplace 唯一性和紧性；实窗先拆非负，端窗比的间断集无参考端点质量。计算 $\mathbb E|U_F|^2$ 时，两批编号互异的项正是同一公式取 $2j$，其余项由
$$
           C_{F,j}\mu^{-2j}\sum_{l=j}^{2j-1}\mathbb E(M)_l
$$
上控。$M=|\mathcal C|$，在每个固定 $t,s$ 的格距极限有 $\mathbb E(M)_l\to\mu^l$，见[计数的阶乘矩](exchange.md#中心误差和两个边缘)。所以重合项趋零，得均方收敛。其余范数用 $|U_F|\le\|F\|_\infty(M)_j/\mu^j$。特别地，(1) 与所乘的整簇读数是否相关无关，后者只须有一个高于一阶的一致矩界。

## 将余图指定桥补入整簇

令 $L(v)$ 表整簇定标时间，$\ell=L(v)-\widehat{L(v)}$，$v$ 光滑实紧支。给定 $\mathcal C$ 后，在剩余的 $a$ 图上以**无场**连续读取 $j$ 条普通 $f,f$ 桥，记未归一积分为 $\Pi^a_j$。令 $W=\sum_{i=1}^j L_i(v)$ 为它们的时间和，$z\in\mathbb R$。有
$$
 \boxed{\quad
      \widehat{e^{\mathrm i z\ell}\,\Pi^a_j(F)}
        -\widehat{e^{\mathrm i z\ell}}\,
              \mathcal B^{\otimes j}(e^{-\mathrm i z W}F)
                 \longrightarrow0
                 \quad\text{于全部固定有限次范数} .
       \quad}                                                       \tag{2}
$$
这里 $\Pi^a_j$ 的帽还要对原场源簇取平均。证明用有限图精确式
$$
          \widehat{e^{\mathrm i z\ell}\,\Pi^a_j(F)}
                     =\widehat{e^{\mathrm i z\ell}\,
                                               U_{e^{-\mathrm i z W}F}} .
                                                                    \tag{3}
$$
右边将抽中的 $j$ 条放到最后读，原 $k+j$ 条的权
$\mu^{k+j}/(k+j)!$ 乘 $(k+j)_j/\mu^j$ 变成 $\mu^k/k!$。末图配分不变。$L(v)$ 在抽中桥上多计的恰为 $W$，中心 $\widehat{L(v)}$ 始终只看**初始** $r$。所以 (3) 成立。现在用 (1) 和条件 Jensen 即得 (2)。不需要在扣过时间的表上再对中心作任何估计。

将 $F$ 只取为端窗比的乘积，按同色配对求和，(2) 给
$$
      \widehat{e^{\mathrm i z\ell}P(\widetilde X)}
           -\widehat{e^{\mathrm i z\ell}}\,
                   \operatorname{Wick}_{H_z}P\longrightarrow0,\qquad
      H_z=G^{1/2}(I+\mathrm i z\alpha G^{1/2}vG^{1/2})^{-1}G^{1/2}
$$
对所有只含受控窗 $|h|\le C f$ 的磁多项式成立。特征函数核以及从条件矩到分布按[高斯积分 (4)](separate.md#从条件矩到分布)。于是当 $\operatorname{supp}v\subset\{f>0\}$，任一聚点都有
$$
     \ell(v)+\frac{\alpha}{2}\sum_{j\in A}\int v{: \widetilde X_j^2:}
                \quad\text{与受控余图磁场独立} .
$$
左侧可以一并保留初始 $r$ 的一致有界读数，或有限个这样的 $v$。余图的纵轴也包含在内。$\ell$ 的各阶界由[两块合并](exchange.md#中心误差和两个边缘)中只给定第一块场源的计算得到，该计算对 $s=0$ 同样成立。

(3) 还允许把 $L(v)$ 换成任意逐条相加的实读数 $\sum_{\gamma\in\mathcal C}A(\gamma)$，在 $W$ 处作同样代换，中心可以任取 $r$ 的函数。只要 $e^{-\mathrm i z W}F$ 满足 (1)，就仍有 (2)。对一般 $A$ 未断言中心化后紧，也未把新核等同于上述逆算子。这里的无场图是**抽出全部源桥后的余图**。公式没有将 $a$ 的边缘换成无场原图的振幅律。
