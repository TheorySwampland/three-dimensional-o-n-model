# 首达当前图上的高阶磁张量

**研究推导，待复核。** 取[首达时整张二点差](spike.md)的三维零场最近邻球面、固定有限整数 $N\ge3$、偶周期磁化率端点 $\beta_*$ 原温度周期热力学极限、W 和 $3/2<\rho<2$ 宽二荷纪录共同子列。保留其起窗 $w$、镜像终窗 $h$、首达点 $y$、当前图 $q$、开正侧内盒 $D$ 和 $a,\ell$。以下测的是**当前图本身**。固定格距先取热力学极限，再在归一桥的实际首达报告律下读依概率收敛。

## 结论

置 $n=R^3$，在盒内令
$$
   U_i=X_i/\sqrt n,\quad X_i=\sqrt{2/g_R}\,s_i,\qquad
   A=\langle UU^\top\rangle_{\mathbf1},\quad
   l_i=\ell_i/\sqrt n,\quad b_i=h(i/R)/\sqrt n .
$$
$U$ 在当前图取实际半径。$l^\top b=1$，$X^c(h)=b^\top U^c$。用 $\mathbb R^{D_R}$ 的计数内积，$D_R$ 是盒的格点表。对颜色表 $\mathbf c=(c_1,\ldots,c_k)$ 记
$$
    H_{\mathbf c}=\left\langle
             {:} U^{c_1}\otimes\cdots\otimes U^{c_k}{:}_A
                                         \right\rangle_q .
$$
右边的 Wick 排序按初图协方差。

若 $\mathbf c$ 只用至多 $N-2$ 根轴，或有一根轴只出现两次而余下标号只用至多 $N-2$ 根轴，则每个固定 $k\ge1$ 有
$$
   \boxed{\qquad
          \left\|H_{\mathbf c}
              -\mathbf1_{\{k=2,\ c_1=c_2\}}\,a\, l\otimes l
             \right\|_{\rm HS}\longrightarrow0
                    \quad\text{依概率}.
           \qquad}                                                  \tag{1}
$$
指标不符时第二项作相应维数的零张量。特别 $k<2N$ 时包含全部颜色，因为任一颜色只出现奇数次的表恒为零。只用至多 $N-1$ 根轴时，$k<4(N-1)$ 也全部包含。三、四分量连 $a$ 也趋零。各标号的格点测试可在看到首达报告以后再选，(1) 不另付点数。

## 归一外腿的一行

取两根空轴 $e,f$，余下 $N-2$ 根轴合成表 $S$。在当前图加一根外腿
$$
                         F=X_y^e/V(y,h).
$$
对开正侧的任一磁词 $P$，前缀拼接给出
$$
                      \langle F P\rangle_q=\mathcal T_R(P).
$$
确实活动端到真首达时未扣过 $y$，更未使用开正侧。由[全部 Wick 行 (2)](linear.md#把真面的平方界用于全部报告)，
$$
     J_k=\langle F{:}U^{\otimes k}{:}_A\rangle_q,\qquad
     J_1=l\otimes e,\qquad
        E_{w,h}\|J_k\|_{\rm HS}^2\to0\quad(k\ne1).                 \tag{2}
$$
另由[前缀收缩](linear.md#把真面的平方界用于全部报告)和[薄层 (2)](layer.md#结论)，
$$
                      E_{w,h}\|J_k\|_{\rm HS}^2\le k! C^{k+1}.
                                                                    \tag{3}
$$
这里 $J_0=0$，盒离面正距固定。

下文可取一条确定性的报告列，要求 (2) 的各固定阶结论、[二点及首根式 (1)](spike.md#结论)、同页 (6) 的全阶界、$\|l\|=O(1)$ 和[当前单窗的首根展开](../spur/single.md#任意分量只可能漏掉一个首根)都成立，并有 $\|J_k\|^2\le C_*^{k+1}k!$。若 (1) 在概率上失败，可沿违例概率有正底的子列作此选取。先按各全阶界及 (3) 的几何求和截到足够大的固定常数，再按固定阶数递增取对角线。单窗展开在本页单位下是
$$
       e^{-t^2G_R(h,h)/2}\langle e^{tX^1(h)}\rangle_q
                          =1+\tfrac12 a t^2+o(1)
                                                                    \tag{4}
$$
在复紧集上一致。以下只对这种确定性序列工作。

## 小剂量实报告

只对 $S$ 的坐标观察 $Y=\sqrt s\,U^S+Z$，固定充分小的 $s>0$，$Z$ 标准高斯。令 $Q$ 为 $\mathcal N(0,\Gamma)$，$\Gamma=I+sA_{SS}$。给定 $U$ 的报告密度相对于 $Q$ 记作 $w_Y$。各量都不除以当前图的报告配分。定义
$$
 \begin{aligned}
    P_Y&=\langle w_Y\rangle_q,\qquad
    L_Y(i)=\langle w_Y F U_i^e\rangle_q,\\
    K_Y(j,k)&=\langle w_Y (U_j^f U_k^f-A_{jk}^{ff})\rangle_q,\\
    T_Y(i,j,k)&=
         \langle w_Y F U_i^e (U_j^f U_k^f-A_{jk}^{ff})\rangle_q .
 \end{aligned}
$$
在参考高斯 $Q$ 下，
$$
 \begin{aligned}
     E_Q\big[|P_Y|^2+\|K_Y\|_{\rm HS}^2\big]&\le C,\\
     E_Q\big[\|L_Y-l\|^2+\|T_Y\|_{\rm HS}^2\big]&\to0 .             \tag{5}
 \end{aligned}
$$
实际 $P_Y$ 严格正。为证 (5)，对白化后的 $z=\Gamma^{-1/2}Y$ 用[一步 Hermite 恒等式 (1)](../forecast/signal.md#恒等式)。保留的 $e,f$ 槽与 $S$ 的协方差为零，故它们的均值及排序单位都不变。每项的 $m$ 阶 Hermite 系数由相应的初始 Wick 表追加 $m$ 根 $S$ 槽，再在后 $m$ 槽各乘
$$
                         B=\sqrt s\,\Gamma^{-1/2}
$$
获得。例如
$$
   E_Q[K_Y\otimes\mathsf H_m(z)]
          =(I^{\otimes2}\otimes B^{\otimes m})H_{ff,S^m},          \tag{6}
$$
$\mathsf H_m$ 为标准 Hermite 张量，$S^m$ 包括所有相关颜色。$T_Y$ 对应 $J_{m+3}$。由 (3) 后所选的全阶界和 $\|B\|\le\sqrt s$，在 Parseval 中除以 $m!$ 后尾项一致几何可和。每个固定阶使用 (2) 即得 (5)。这里 $s$ 先按所选截断常数固定，无需随格距缩小。

## 有报告后的同一列比较

在当前图乘 $w_Y$ 后归一。仅产生实场和逐点半正定的二次惩罚，且两者都保留 $e,f$。因此[一根共同空轴的正半定性 (2)](../schur/gram.md#何处确实半正定)仍成立，二次惩罚和有号测试的依据见[空轴二阶展开 (3)](../schur/triangle.md#梯度与缺额)。两根空轴使指定接法 $y\to i,j\to k$ 的质量可直接以 $e,e,f,f$ 四根实轴读取。于是对每个 $j$，
$$
       L_Y\odot K_Y(j,\cdot)
              -P_Y\,\operatorname{Sym}_{i,k}T_Y(i,j,k)\succeq0 .
                                                                    \tag{7}
$$
这里 $\odot$ 是对称积。归一配分乘回两份，活动腿的正单位 $V(y,h)$ 只除一次。两处 $A_{jk}^{ff}$ 精确抵消。尤其 (7) 没有除以未知的 $P_Y$。

由 (5)，将 (7) 左端的 $L_Y$ 换成 $l$ 后，所付误差在全部三槽的 Hilbert–Schmidt 范数依 $Q$ 概率趋零。$P_Y T_Y$ 也一样。因 $\|l\|$ 上下有正界且 $\|K_Y\|_{\rm HS}$ 紧，用[每一列的负特征值 (5)](spike.md#每一列的负特征值)，以 $P_l$ 表到 $l$ 的正交投影，得
$$
                     \|K_Y-P_lK_Y P_l\|_{\rm HS}
                               \longrightarrow0
                             \quad\text{依 }Q\text{ 概率}.
$$
由 (5) 也在 $L^{4/3}(Q)$ 趋零。对固定的 $m$ 可把两项换成 (6) 中的 Hermite 系数，仍在张量范数趋零。确实用任一单位张量测试该系数，得到的矩阵值 $m$ 阶 Hermite 多项式有一致的四阶范数，逐元素用高斯超收缩再合并平方和即可。最后 $\|B^{-1}\|$ 一致有界，因为 $s>0$ 固定且 $\|A\|_{\rm op}$ 有界。故
$$
      \left\|H_{ff,S^m}-
                (P_l\otimes P_l\otimes I^{\otimes m})H_{ff,S^m}
                              \right\|_{\rm HS}\to0.               \tag{8}
$$

## 全局转动与对称化

现在设 $k\ge3$。在 (8) 中 $e,f$ 可以任取。先看全部颜色均在 $S$ 中的一个词 $\mathbf c$。任选一个槽 $i$，记其颜色为 $c$。将该槽改成 $f$，对所得 Wick 词在 $c,f$ 平面作无穷小旋转。当前图和初图的排序二点都保持转动不变。故精确地
$$
                H_{\mathbf c}
                 =\sum_{\substack{j\ne i\\c_j=c}}
                           H_{\mathbf c(i,j\to f,f)} .             \tag{9}
$$
右边每项由 (8) 在槽 $i$ 离 $l$ 的正交投影趋零。由于 $i$ 任取，整张表距 $P_l^{\otimes k}$ 的像趋零。用 $b^{\otimes k}$ 测试，由 $l^\top b=1$ 和 (4) 的多色极化知像中的系数也趋零。这里极化只在同一个窗 $h$ 的颜色向量上，任意实方向归结为单位方向乘长度。

再看恰有两枚 $f$、其余在 $S$ 的表，按 (8) 先写成 $u\otimes u\otimes C+o_{\rm HS}(1)$，其中 $u=l/\|l\|$。固定一个 $c\in S$，把两枚 $f$ 都写成 $c$。该全 $S$ 词已证趋零。用 (9) 于其中第一枚新增的 $c$，右侧每项经 (8) 后均由同一份 $C$ 改变槽的位置得到。若 $C$ 有 $r$ 枚 $c$ 槽，则余下 $r+1$ 枚 $c$ 的求和正是
$$
                   (r+1)\operatorname{Sym}(u\otimes C).
$$
因 $C$ 对原有的 $r$ 枚 $c$ 槽对称，上式范数平方至少 $(r+1)\|C\|^2$。展开平方后，对角项给此数，两种不同插入位置的内积均为 $C$ 收缩一枚 $u$ 的范数平方。故 $C\to0$。结合二阶的[整张二点差 (1)](spike.md#结论)证明 (1)。
