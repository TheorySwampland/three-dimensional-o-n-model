# 实心盒的一道均匀薄层与两种抽样间距

研究推导，待复核。三维最近邻零场 XY。采用[平行键判据](../fidelity/matching.md)的整层几何和[同时微调全盒](contrast.md#选取同一个中间点)的做法。这里的底图只有两种键强，最小值大于 $1/20$。在出现大负混合导数的同一点，原二点的相对损失至多为 $R^{-1+o(1)}$，全盒温度对数导数至多为 $R^{o(1)}$。测试键可以出现在薄层以外。两组各自平行，允许两组方向不同。

## 结论

若 $\beta_\chi<\beta_c$，在开温带内几乎每个 $\beta$，下述结论适用于每个充分大的二进 $R$。取 $1<p<3/2$ 满足[严格幂次](../xy/endpoint.md#结论)，记
$$
        2<d<3,\qquad 3-d<\alpha<\gamma<1,\qquad L=\log R .
$$
在边长为 $2AR$ 的自由立方盒 $Q_{AR}$，固定 $x=0,y=R e_1$，$A$ 为充分大的固定整数。除去第一格方向从深度 $j$ 到 $j+1$ 的全部键、$j$ 取 $[R/4,3R/4]$ 内的连续 $\lceil C_0 L\rceil$ 个整数，其余全盒键强一致为 $b$。这些例外的穿面键组成 $D$，都取强度 $s$。可使
$$
           0\le \beta-b\le\beta L/R,\qquad 1/20<s<b .
$$
记 $F$ 为这张图中 $x,y$ 的点积，$F_0$ 为全盒强度 $\beta$ 时的点积。$D_H=\sum_{e\in H}\partial_{J_e}$，把全部无向键组成的集合记作 $\mathcal E$。有两个非空不交键集 $E_1,E_2$，每组内部方向相同、强度相同，$E=E_1\cup E_2$，同时满足
$$
 \boxed{\begin{aligned}
  F&\ge (1-R^{-1+o(1)}) F_0,\qquad F_0\ge c_\beta R^{-3/2},\\
  D_{\mathcal E}\log F&\le R^{o(1)},\qquad
                           D_{D\cup E}\log F\le R^{-1+o(1)},\\
  -D_{E_1}D_{E_2}F&\ge c L^{\gamma-\alpha} D_E F>0,\\
  \operatorname{dist}(E,\{x,y\})&\ge R^{1/3}/L,\qquad
              \sup_{e\in E}\sum_{f\in E\setminus\{e\}}
                      (1+\operatorname{dist}(e,f))^{-d}=o(1).
 \end{aligned}}                                                     \tag{1}
$$
用两端点集的最小最大范数距离。各处 $R^{o(1)}$ 均可取 $C L^2\exp(2L^\gamma)$。最后一行可取 $d=pq$，将核换成两键四对端点的全格 $G_{\beta_c}^q$ 之和，特别可取 $q=2$。第三行对数幂可取任意严格小于 $2p-2$ 的正数。由[半径耦合及熵界](cable.md#三维自由盒上的双向估计)，在 $D\cup E$ 上有源与真空的完整电缆半径联合律，总变差和双向相对熵都至多为 $R^{-1+o(1)}$。

## 同一处的整盒导数

全图强度为 $\beta$ 时两端点积的下界见[自由盒的比较](contrast.md#在起始图选点)，这里固定端点，用同样的触面损失即可。沿全盒温度积分，得开温带内几乎处处 $D_{\mathcal E}\log F_0\le C_\beta L^3$，证明为对[温区积分 (3)](contrast.md#在起始图选点)只取这一对点。因有 $\gtrsim R/L$ 个不重叠的候选薄层，可选择一个 $D$ 使 $D_D\log F_0\le C_\beta L^4/R$。置
$$
    a=L/R,\qquad w_e=\mathbf1_{e\in D}+a\mathbf1_{e\notin D},
    \qquad J_e(t)=\beta-tw_e\quad(0\le t\le\beta-1/20).
$$
$h_e=\partial_{J_e}F\ge0$，$M_{ef}=-\partial_{J_e}\partial_{J_f}F$，$W=\sum_e w_e h_e=-dF/dt$。起点有 $W/F_0\le C_\beta L^4/R$。在终点，用[薄层的首次越界](../fidelity/matching.md#一道薄层)，有 $F\le R^{-5}$。确实在层内部，即使横向仍保持原来的 $\beta$，单步系数和也至多为 $2\beta+1/20<1$，这里用[三维上界](../erosion/quartet.md)。割开中间一面再逐边恢复的代价至多为 $O_A(R^2)$ 乘宽度的负指数。$C_0$ 预先取充分大。

因此 $W/F_0$ 必须经过
$$
      R^{-1} e^{L^\gamma}\le W/F_0\le R^{-1}e^{2L^\gamma}.
$$
如[中值论证](contrast.md#选取同一个中间点)，在首次达到上门槛与此前最后一次达到下门槛之间，可取一点使
$$
      \sum_{e,f}w_e w_f M_{ef}\ge \beta^{-1} L^\gamma W,\qquad
         0\le1-F/F_0\le \beta R^{-1}e^{2L^\gamma}.                  \tag{2}
$$
此后固定这张图，$b=\beta-at$，$s=\beta-t$。有 $D_D F\le W$，$D_{\mathcal E}F\le W/a$。前者控制薄层，后者包括任意格方向、任意位置的键。

## 稠密区与稀薄区的联合抽样

使用[双副本平方展开](../../../ising-to-o-n/work/infrared/sharpness/flow.md#平方恒等式)给出的单侧界
$$
                      M_{ef}\le2\min(h_e,h_f).                     \tag{3}
$$
从 (2) 的有序对中先去掉下列各类键涉及的所有项。

* 距 $x$ 或 $y$ 不超过 $R^{1/3}/L$ 的键，均在 $D$ 外，权重和为 $O(L^{-2})$。
* $h_e>W$ 的键，权重和至多一。
* $h_e<R^{-10}$ 的键。

前两类按另一条键的 $h$ 用 (3)，损失至多 $C W$。末类损失至多 $C_A R^{-4}=o(W)$，用 $F_0\gtrsim R^{-3/2}$。以下在余下的键上取样。

令 $m_1=\lceil L^{\alpha/3}\rceil$，$m_2=\lceil (L^\alpha/a)^{1/3}\rceil$。$D$ 内的键赋予间距参数 $m_1$，其余键赋予 $m_2$，记为 $m_e$。辅助图把两条不同键的距离不超过 $2\min(m_e,m_f)$ 时连边。任一键的邻点权重和至多
$$
                    C(m_1^3+a m_2^3)\le C' L^\alpha.               \tag{4}
$$
取小的常数 $c_0>0$，令 $u=c_0 L^{-\alpha}$，$p_e=u w_e$。可以抽一个独立集 $I$，使每个独立集 $B$ 满足
$$
                        \Pr(B\subset I)=\prod_{e\in B}p_e .         \tag{5}
$$
给出适于不等入选率的细节。对诱导子图 $T$，置 $Z_T=\sum_{B\subset T\text{ 独立}}\prod_{e\in B}(-p_e)$。由 (4)，可使全部 $p_e\le1/4$，每个邻域的 $p$ 之和至多 $(\log2)/4$。归纳有 $Z_T>0$ 及 $Z_T/Z_{T-e}\ge1-2p_e$。事实上在 $T-e$ 内逐点删去 $e$ 的邻点，按归纳假设
$$
   Z_{T-N[e]}/Z_{T-e}\le\prod_{f\sim e}(1-2p_f)^{-1}
                     \le\exp(4\sum_{f\sim e}p_f)\le2 .
$$
代入 $Z_T=Z_{T-e}-p_e Z_{T-N[e]}$ 即得。对全部候选点的图 $T$，赋予独立集 $B$ 质量 $(\prod_{e\in B} p_e)Z_{T-N[B]}$，其中 $N[B]$ 为闭邻域的并。展开后由容斥得 (5)，取空集也给出归一化。

## 保持符号并限制总响应

把 $I$ 中各键独立公平分到 $I_1,I_2$。由 (5)，
$$
     \mathbb E[-D_{I_1}D_{I_2}F]
            =\frac{u^2}{4}\sum_{e\ne f,\ e\not\sim f} w_e w_f M_{ef}
            \ge c u^2 L^\gamma W .                                 \tag{6}
$$
确实交叉和只略去对角及相邻对，按 (3)、(4) 损失至多 $C L^\alpha W$，而 $\alpha<\gamma$。没有把混合导数按正负重新选取。

还须排除极少数总响应很大的样本。$0\le h_e/W\le1$ 对所有候选键成立。(5) 对非独立集左侧为零，所以
$$
  \mathbb E\exp(D_I F/W)
     \le\prod_e[1+p_e(e^{h_e/W}-1)]
     \le \exp((\exp(1)-1)u).
$$
第一步按入选指标展开乘积，全部系数非负。$D_I F>L^2 W$ 的概率于是至多 $C e^{-L^2}$。由 (3) 在任一样本上 $-D_{I_1}D_{I_2}F\le C_A R^6 W$，故丢掉这些样本后 (6) 仍成立，常数可调整。因 $\mathbb E D_I F\le uW$，可选一份剩余样本使
$$
       -D_{I_1}D_{I_2}F> c' L^{\gamma-\alpha}D_I F .
$$
再按每组的格方向和是否属于 $D$ 各分为至多六类。选择一对类使其交叉和至少为原值的 $1/36$。两类均非空，且新分母只减小，得到 (1) 第二、三行。

最后核对间距。对任意入选中心键，距其 $l$ 至 $2l$ 的其它键，$D$ 内的数目至多为 $C m_1^{-3}\min(l^3,L l^2)$，只须考虑 $l\ge m_1$。$D$ 外的数目至多为 $C(1+l^3/m_2^3)$，这里也只须从 $l\ge m_1$ 开始。前者用薄层厚度和 $D$ 内间距，后者用 $D$ 外间距，即使中心属于 $D$ 仍成立。乘 $l^{-d}$ 按二进半径相加，总和至多
$$
          C\big[L^{3-d-\alpha}+m_1^{-d}+
                           a L^{-\alpha} R^{3-d}\big]=o(1).
$$
这证明了 (1)。

## 单键改权

同一对 $E_1,E_2$ 还给出[单键的定向均值平方改权](../fidelity/matching.md#只按一条键的角流平方改权)的亏量版本。去掉交叉和中 $M_{ef}\le0$ 的项，将每一对交给 $h$ 较大的一端。按 $h_e$ 加权平均，存在 $e\in E$ 和另一组的子集 $B$，使
$$
     h_e\ge R^{-10},\qquad
     0<h_f\le h_e,\qquad b_f=2\mathbb E_0 n_f-\mathbb E_{\nu_e}K_f>0
                           \quad(f\in B),\qquad
            \sum_{f\in B} b_f\ge c L^{\gamma-\alpha}.
$$
确实 $b_f=J_f M_{ef}/h_e$，而 $J_f\ge1/20$。这里没有按弱键强度另外归一。仍须限制该总亏量，或直接限制 (1) 中带完整符号的混合导数。如果只估计两组同向或只在 $D$ 内估计，尚未覆盖这项检验。
