# 改图短程行和与普通桥硬命中

**研究推导，待复核。** 用三维最近邻零场 XY 在 $\beta_\chi$ 的全格自由态，$G(x)$ 为点积二点，$g_r=G(r e_1)$，$|x|=|x|_\infty$，$Q_r=\{|x|\le r\}$，$X_r=\sum_{Q_r}G$，$A_r=X_r/r^3$，$D_r=A_r X_r$。同时允许任意有限最近邻图 $0\le J\le\beta_\chi$，在图上取[删圈](erase.md)的 $p,F=F^p$，补零到全格。设 $S\subset Q_{KR}$，非负源 $w$ 支于 $Q_{KR}$，$w_i\le1/\sqrt{R^3 X_R}$，$K\ge1$ 固定。记 $m=Fw$，由[两尺度估计 (1)](../../infrared/scale.md#结论与临界点)有 $\max m\lesssim_K\sqrt{A_R}$。

## 从任意削弱行和到硬命中

取二进半径 $s=1,2,4,\ldots,r$，其中 $r$ 为不小于 $4KR$ 的最小二进数。设有 $\Lambda\ge1$，使每个 $i\in S$ 与这些 $s$ 均满足
$$
           \sum_{y\in i+Q_s}F_{iy}
               \ \ge\ \frac{X_s}{\Lambda}\frac{m_i}{\sqrt{A_R}} .    \tag{1}
$$
假设对全部 $p$ 成立，或只对[分档](erase.md#收尾)的终态成立。置
$$
 C_+(S)=\bigg(\inf_{\nu\ge0,\ \nu(S)=1,\ \operatorname{supp}\nu\subset S}
                   \nu^{\mathsf T}G\nu\bigg)^{-1},
 \quad B=A_R C_+(S),\quad N=A_R|S| .
$$
设 $S$ 非空，故 $0<B\le N$。空集的命中量和容量均取零。则
$$
 \boxed{\quad
    \Pi^{\mathbf1}_{ww}(\gamma\cap S\ne\varnothing)
       \ \lesssim_K\
      \Lambda^2 B\,(1+\log(N/B))
              \big(1+\log(N/B)+\log(2+\log R)+\log\Lambda\big)^2.
 \quad}                                                             \tag{2}
$$
如 $X_u/X_s\le C_0 (u/s)^\rho$ 对所有 $u\le s$ 成立，$\rho>0$，可删去 $\log(2+\log R)$，常数允许依赖 $C_0,\rho$。这里容量用的是全格原始 $G$，没有取自由孔集的核。

(1) 可以用[任意削弱图行和 (3)](../interior/mean.md#从另一端开始)在 $X_R\ge c R^{3/2}$ 时实现，代价为
$$
                  \Lambda\lesssim_{K,c}
                 \left(2+\max_{u\le r}X_u/u^{3/2}\right)^6 .        \tag{3}
$$
事实上以 $i$ 为心的 $Q_r$ 覆盖 $w$，其行和至少为 $X_R m_i/\sqrt{A_R}$，将所引公式用于 $s,r$，再用 $X_s\le s^{3/2}(2+\max_{u\le r}X_u/u^{3/2})$。一般右侧再乘 $\max(1,R^{3/2}/X_R)$ 即足够。下面证明 (2)，并给出只检查一部分尺度的版本。

## 所有壳的二次和

对非负向量 $\mu$ 支于 $S$，写
$$
  H=\mu^{\mathsf T} F\mu,\qquad
  H_*=\sum_{i,j}\mu_i\mu_j A_{1\vee|i-j|},\qquad
  a_s=1-X_s/X_{2s}\ (s<r),\qquad a_r=1 .
$$
有
$$
 \boxed{\quad
  \sum_{s\le r}\frac{a_s}{X_s}
       \sum_y\left(\sum_{i:\,|i-y|\le s}\mu_iF_{iy}\right)^2
       \ \lesssim\ H\big(1+\log_+(H_*/H)\big)^2.
 \quad}                                                             \tag{4}
$$
$H=0$ 取零。所有半径和均限于所定二进数。这里证明所用的开迹属于**两份合并的副本**，与 (2) 的普通单副本桥不同。

固定 $i,j$，写 $d=1\vee|i-j|$。把左边展开，对 $y$ 按 $1\vee |i-y|\vee |j-y|$ 向上取整到二进数 $s$。此时 $s\ge d/2$，该项从全部更大球得到的总系数为 $\sum_{u\ge s} a_u/X_u=1/X_s$。先在一壳上用 $F_{iy}\le G(i-y)$ 和两尺度估计，较远的一腿至多 $C A_s$，另一腿总和至多 $X_s$。故该壳除以 $X_s$ 后贡献至多 $C A_s$。

第二个上界是 $C F_{ij}(1+\log_+(A_s/F_{ij}))$。零端腿时直接为零。在 $pJp$ 上记不带端点因子的核为 $L$。在[合并开迹 (1)](../../switch/background.md#定理)取零背景，$Y_E$ 表示这条从 $i$ 到 $j$ 的迹在壳内任意给定子集 $E$ 访问的不同点数，测度总量为 $L_{ij}$。令 $\mathcal E$ 表示对此未归一测度的积分。若 $L_{ij}=0$，则由单访即得所需。否则先取 $|j-y|$ 较大的半壳。$L_{yj}\le C A_s$，其中 $L_{yj}\le L_{ij}$ 的项直接付 $L_{ij}\sum_y L_{iy}\le L_{ij}X_s$。余点按 $L_{yj}/L_{ij}$ 的二进区间分组。在同一组 $E$，
$$
 \begin{aligned}
 \mathcal E Y_E&=\sum_{y\in E} L_{iy} L_{yj},\\
 \mathcal E Y_E^2
       &\lesssim\sum_{y,z\in E} L_{iy} L_{yz} L_{zj}
         \lesssim X_s\mathcal E Y_E.
 \end{aligned}
$$
最后一步用 $L_{zj}\le 2 L_{yj}$ 与 $\sum_{z\in E}L_{yz}\lesssim X_s$。故 Cauchy–Schwarz 给每组 $\mathcal E Y_E\lesssim L_{ij} X_s$。再乘回 $p_i p_j$，中间点因子 $p_y^2\le1$。组数至多 $C(1+\log_+(A_s/L_{ij}))$，其余半壳交换两端即可。

合并两个上界，因 $A_s\lesssim (d/s) A_d$ 于 $s\ge d/2$，对 $s$ 求和给每对 $i,j$ 至多
$$
                 C F_{ij}\big(1+\log_+(A_d/F_{ij})\big)^2.
$$
具体地，$s\le d A_d/F_{ij}$ 时壳数为对数阶，余下的壳按 $C A_s$ 求和。不妨把括号放大到 $1+\log(1+A_d/F_{ij})$。函数 $x\mapsto (1+\log(1+x))^2$ 在 $x\ge0$ 递增且凹。按 $\mu_i\mu_j F_{ij}/H$ 用 Jensen 即证 (4)。

## 改图上的正能量

记 $E_s(\nu)=\sum_{|i-j|\le s}\nu_i\nu_j$，只取非负 $\nu$。按边长 $s$ 的格胞分组，$E_s(\nu)$ 与胞质量平方和只差固定倍数，因每胞只有有界个邻胞。置 $\nu_i=\mu_i m_i/\sqrt{A_R}$。固定一胞，将 (1) 乘 $\mu_i$ 后在胞内求和，右侧为 $X_s/\Lambda$ 乘该胞的 $\nu$ 质量。左侧只用该胞周围 $O(s^3)$ 个 $y$。平方、按胞求和并用 Cauchy–Schwarz 及有界重叠，即得
$$
 \Lambda^{-2} A_s E_s(\nu)\lesssim
        X_s^{-1}\sum_y\left(\sum_{|i-y|\le s}\mu_iF_{iy}\right)^2.
$$
另一方面，
$$
  \nu^{\mathsf T} G\nu\lesssim\sum_{s\le r} a_s A_s E_s(\nu).
$$
事实上 $8s\le |i-j|<16s$ 时，$G(i-j)\le g_{8s}\lesssim (X_{2s}-X_s)/s^3\lesssim a_s A_s$，因为 $Q_{2s}\setminus Q_s$ 上 $G$ 至少为 $g_{6s}$，且 $X_{2s}\lesssim X_s$。而 $E_{16s}\lesssim E_s$，有限短距用 $s=1$ 的正权吸收。结合 (4) 得
$$
       \nu^{\mathsf T}G\nu\lesssim
                \Lambda^2 H\big(1+\log_+(H_*/H)\big)^2.              \tag{5}
$$

还用到
$$
            H_*\lesssim (1+\log R)\, \mu^{\mathsf T}G\mu .          \tag{6}
$$
每个 $s$，按胞分组。对一胞 $C$，令 $\mu_C$ 为限制，$u$ 为胞向各面放大 $s$ 后的指示。$u^{\mathsf T}G\mu_C\ge X_s\mu(C)$ 且 $u^{\mathsf T}Gu\lesssim s^3 X_s$，故 $A_s\mu(C)^2\lesssim\mu_C^{\mathsf T}G\mu_C$。按胞求和，再对所有二进半径求和即得 (6)。若有上文统一下增长，取固定大 $L$ 使 $X_{Ls}-X_{3s}\gtrsim X_s$，由轴向比较有 $A_s\lesssim g_{3s}$，所以 (6) 不需要对数。

## 截断低响应点

设某一分档终态有 $M=\sum_{i\in S}m_i^2>B^2/N$。只保留 $m_i\ge \delta\sqrt{A_R}$ 的点，其中 $\delta=B/(2N)$，取 $\mu_i$ 为保留点上的 $m_i$，其余置零。则 $\sum_i\mu_i m_i\ge 3M/4$。对 $E=\nu^{\mathsf T}G\nu$，有
$$
       E\ge\frac{9M^2}{16B},\qquad H_*\le C(1+\log R)\delta^{-2} E.
$$
第一式用容量定义，第二式用 (6)。故 (5) 中令 $x=E/H$，得到
$$
        x\lesssim\Lambda^2
          \big(1+\log_+((1+\log R)\delta^{-2}x)\big)^2 .
$$
把 $x/\Lambda^2$ 自己的对数项吸收到左侧，得到
$$
   M^2\le C_K B\Lambda^2
      \big(1+\log(N/B)+\log(2+\log R)+\log\Lambda\big)^2
                     \sum_{i,j\in S}m_iF_{ij}m_j .
$$
利用[分档末式 (5)](erase.md#改图只需检查一项非负读数)，取 $M_*=B^2/N$，$M_0\lesssim_K N$，就证明了 (2)。只要上述行和下界在终态的保留点上成立即可。

## 只检查一部分尺度

可将全部半径改为某个固定非空子集 $\mathcal R$，允许 (1) 中的 $\Lambda$ 改成依半径变化的 $\Lambda_s\ge1$。改用核
$$
       \mathcal J_{ij}
           =\sum_{s\in\mathcal R}\frac{a_s A_s}{\Lambda_s^2}
                                        \mathbf1_{\{|i-j|\le s\}},
$$
其中 $a_s$ 仍用原来全部半径的定义。这样 (5) 左边改为 $\nu^{\mathsf T}\mathcal J\nu$，右边去掉 $\Lambda^2$。若 $1\in\mathcal R$ 且 $\Lambda_1\lesssim1$，以此核定义正容量 $C_{\mathcal J}(S)$，有 $B'=A_R C_{\mathcal J}(S)\lesssim N$。设在 $S$ 上
$$
              H_*\le L\sum_{i\in S}\mu_i^2\quad(\mu\ge0)
$$
且 $L\ge2$，例如可取相应核在 $S$ 上的最大行和再加二。则
$$
        \Pi^{\mathbf1}_{ww}(\gamma\cap S\ne\varnothing)
             \lesssim_K B'(1+\log_+(N/B'))
                         (1+\log_+(N/B')+\log L)^2.                \tag{7}
$$
确实截断时取 $\delta=B'/(2N)$，$H_*\lesssim L\delta^{-2}\nu^{\mathsf T}\mathcal J\nu$ 来自对角项，其余证明不变。这里 $S$ 可先拆成若干部分，每部分套用 (2) 或 (7)，再对硬命中作并集估计。

## 不需要行的最大值

还有一条适用于随机 $S$ 的简单版本。沿用 (7) 的核，令
$$
         Z=A_R\sum_{i,j\in S} A_{1\vee |i-j|}.
$$
给定参数 $L\ge2$ 和固定 $c_0>0$，若 $N+Z\le L^{c_0}$，则
$$
        \Pi^{\mathbf1}_{ww}(\gamma\cap S\ne\varnothing)
                \lesssim_{K,c_0}(B'+L^{-10})(\log L)^3.             \tag{8}
$$
事实上直接用 $\mu=\mathbf1_S m$，$H_*\lesssim_K Z$。又由[逐点上界](erase.md#收尾)有 $m_i\lesssim_K q_i\sqrt{A_R}$，故
$$
     H\ge\sum_{i\in S}q_i m_i^2\gtrsim_K A_R^{-1}\sum_{i\in S}m_i^4
                       \ge M^2/N.
$$
若 $M\ge L^{-c_0-30}$，则 (5) 改写后给 $M^2\lesssim_{K,c_0} B' H(\log L)^2$，因为 $\nu$ 的总质量恰为 $M/\sqrt{A_R}$。在[分档末式 (5)](erase.md#改图只需检查一项非负读数)使用 $\epsilon=C_{K,c_0}(B'+L^{-10})(\log L)^2$，取 $M_*=L^{-c_0-30}$ 就证明了 (8)。这里只要 (1) 在所选尺度成立，不用 (7) 的额外行和假设。
