# 只用四分量二点上盖控制秩一增量给投影表的信息

**研究推导，待复核。** 接[弱底图上的增量](background.md)。对原图不再作聚合物展开。下界用原单元的[严格纵横差](../../../ising-to-o-n/work/embedding/association/gap.md)，上界用四分量的[两块振幅和异轴负关联](../../../ising-to-o-n/work/os/vector/cluster.md#振幅单调差与正链权)。先给出可单独使用的曲率估计。

## 两种曲率界

给有限铁磁单位球面图 $J_{ij}\ge0$ 一份任意非负实场 $u_iX_i$。$Y$ 为横轴，写
$$
  K_{ij}(u)=E_u Y_iY_j,\qquad
  C_{ij}(u)=\operatorname{Cov}_u(X_i,X_j),\qquad m_i=E_u X_i,
$$
$$
     D(u)=u^{\mathsf T}(K(u)-C(u))u,\qquad
                             w(x)=x^4/(1+x)^3 .
$$
因为整体转动有 $K(u)u=m$，所以对于 $L(t)=\log E_0 e^{\sqrt t\, u\cdot X}$ 有 $-4L''(1)=D(u)$。

1. 任意 $N\ge4$，任意图与耦合，
   $$
                  D(u)\ge \frac1N\sum_i u_i m_i^3
                          \ge c_N\sum_i w(u_i).                    \tag{1}
   $$
2. 在四分量，设 $\max_i\sum_j J_{ij}\le B$，且有非负对称阵 $G$ 满足
   $$
      \sup_{0\le r_i\le1}
          E_{Jr r,\,0}Y_iY_j\le G_{ij},\qquad
                           \sup_i\sum_j G_{ij}\le S .              \tag{2}
   $$
   左边表示将所有边改成 $J_{kl}r_k r_l$，自旋仍取单位长度。则
   $$
                    D(u)\le C(1+B)^2(1+S)^4 \sum_i w(u_i).         \tag{3}
   $$
   特别在零点四阶，
   $$
       (E_0 X_u^2)^2-E_0 X_u^4/3
          \le C(1+B)^2(1+S)^4\sum_i u_i^4 .
   $$

(1) 首项直接用[严格纵横差 (1)](../../../ising-to-o-n/work/embedding/association/gap.md#一个仿射权的两个分量)，即 $K_{ij}-C_{ij}\ge m_i^2 K_{ij}/N$。又 $C_{ii}+(N-1)K_{ii}=1-m_i^2$，故 $m_i\ge u_iK_{ii}\ge u_i(1-m_i^2)/N$，给第二项。以下证明 (3)。

## 四分量的逐边损失

在四分量任意非负实场下，有
$$
 \begin{aligned}
    0&\le K_{ij}(0)-K_{ij}(u)\le \tfrac12 m_i m_j,\\
    |E_u(s_i\cdot s_j)-E_0(s_i\cdot s_j)|&\le m_i m_j .
 \end{aligned}                                                     \tag{4}
$$
按两个平面分块，$X$ 在第一块，$Y$ 在第二块。由[两块格条件](../../../ising-to-o-n/work/os/vector/cluster.md#振幅单调差与正链权)及圆周 Ginibre，给第一块加场后第二块的 $Y_iY_j$ 均值不增，第一块的平面内积均值不减。具体可将场接到共同角零点，第一块配分比随该块的长度不减，固定长度下该块平面内积均值也不减。记 $A_{ij}=E_u X_iX_j-K_{ij}(u)$，其余三根横轴等价，故
$$
          2(K_{ij}(0)-K_{ij}(u))\le A_{ij}\le m_i m_j,
$$
后式用纵向协方差不超过横向二点。整个点积增量为
$A_{ij}-4(K_{ij}(0)-K_{ij}(u))$，得 (4)。

由[逐点 Stieltjes 表示](../fieldpower/local.md#正交场的两侧界)，逐点有
$$
     0\le[(K(u)-C(u))u]_i
                      \le 2[(K(0)-K(u))u]_i .
                                                                    \tag{5}
$$
确实 $m_i(tu)/t$ 是 $t^2$ 的常数加非负简单分式 $1/(1+a t^2)$ 的混合。第一行的中项是该函数在一处的负导数，对每个分式至多为从零至一的下降量的两倍。

## 横轴路径和一处访问

从 $K_{ij}(0)$ 的普通自旋展开中抽出连接两个 $Y$ 标签的配对路 $\pi:i\to j$，允许有重步及重访。记其路径权为 $\omega_{ij}(\pi)$，总和为 $K_{ij}(0)$。令 $n_l(\pi)$ 为路上位置 $l$ 的出现数，含两端，零步路计一个点。给任意 $v\ge0$，记 $a=K(0)v$。则
$$
    \sum_{i,j,\pi}v_i v_j \omega_{ij}(\pi)n_l(\pi)
                   \le v_l a_l+\sum_k J_{kl}a_k a_l .              \tag{6}
$$
确实先付路的起点。余下每处访问记为一步 $k\to l$，抽去该步，将两端改作标签。前后两段分别用两种不同的实色强制连接，这是[切面证明](../../../ising-to-o-n/work/continuity/cut.md#切面)的同一计数。保留所访问的步作为标记，不要求首次。抽掉一枚边副本时可选编号数消去边阶乘的变化，其余配对不动。反向在两份异色链间接回指定步时，起点和终点标签已定，所得路及被标记步唯一。故经 $k\to l$ 的贡献至多
$J_{kl} E_0[Y_iY_k Z_l Z_j]$，$Z$ 为另一根轴。四分量的异轴负关联给 $J_{kl} K_{ik}(0)K_{lj}(0)$，求和即得 (6)。

## 同一条路在正场与零场的比

记 $\mathcal Z(r;u)$ 是将边改为 $J_{ij}r_i r_j$、场改为 $u_i r_i$ 的配分，$0\le r_i\le1$。给路 $\pi$，取各点独立 $r_l^2\sim\operatorname{Beta}(2,n_l(\pi))$，无访问时固定一。则
$$
       K_{ij}(u)=\sum_\pi
         \left(\prod_{\text{步 }ab\in\pi}J_{ab}\right)
         \left(\prod_l \frac1{2^{n_l}(2)_{n_l}}\right)
         \frac{E_r\mathcal Z(r;u)}{\mathcal Z(\mathbf1;u)}.          \tag{7}
$$
这是在边与实场全部展开后固定所抽的横轴路。横轴不在外场中，两个标签必须直接相连。旧点共有 $m_l+n_l$ 次配对时，抽去指定 $n_l$ 次留下的系数与普通 $m_l$ 次系数之比为
$$
          \frac{1}{2^{n_l}(2)_{n_l}}\,
                       \frac{(2)_{m_l}}{(2+n_l)_{m_l}} ,
$$
后一项正是 $E r_l^{2m_l}$。路中跨每条边的带序访问从原编号中依次抽取，余下的编号数留下普通边阶乘。由此也包括两端相同的情形。令 $u=0$ 就得 (6) 中的权。

写 $P(r)=\log[\mathcal Z(r;u)/\mathcal Z(r;0)]$。任意中间半径下，单位自旋的场均值都至多是
$$
                     M_i=\min\{1,(Gu)_i\},
$$
由 (2)、(4) 和整体转动。对一个半径微分，(4) 得
$$
           |\partial_{r_l}P(r)|\le u_l M_l+\sum_k J_{lk}M_l M_k .
$$
所以上式右侧记为 $d_l$ 时，对 (7) 中的同一条路，正场权除以零场权至少是 $\exp(-\sum_l n_l(\pi)d_l)$。这里比较前先按 $\mathcal Z(r;0)$ 重权半径，逐份使用 $P(r)-P(\mathbf1)$ 的下界。由 $1-e^{-s}\le s$ 和 (6)，
$$
           v^{\mathsf T}(K(0)-K(u))v
              \le \sum_l d_l\,a_l(v_l+(Ja)_l).                     \tag{8}
$$

## 大场与小场同时估计

拆 $u=v+w_*$，$v_i=u_i\mathbf1_{\{u_i\le1\}}$。用 $|C_{ij}|\le K_{ij}$、(5) 和 (4) 得
$$
      D(u)\le 2\sum_i (w_*)_i+
                 2v^{\mathsf T}(K(0)-K(u))v+
                 2 v^{\mathsf T}K(0)w_* .
$$
第三项至多 $2 S\sum_i(w_*)_i$。为用 (8)，记
$H=\sum_i v_i^4+\sum_i(w_*)_i\asymp\sum_i w(u_i)$。矩阵 $J,G$ 在每个 $\ell^p$ 上的范数分别不超过 $B,S$。故
$$
   \|a\|_4\le S H^{1/4},\quad \|a\|_\infty\le S,\qquad
   \|M\|_4^4\le8(\|Gv\|_4^4+\|G w_*\|_1)
                                     \le8(S^4+S)H .
$$
在 $d_l$ 中的大场项 $(w_*)_l M_l$ 直接用 $\|a\|_\infty$，余项 $M_l(v_l+(JM)_l)$ 与 $a_l(v_l+(Ja)_l)$ 用四因子 Hölder，即得 (3)。将 $u$ 乘上趋零的参数后比较四阶系数即得所述零场推论。

## 回到真实投影

取真实分量数 $N\ge5$，底图 $J$ 满足 (2)。给它加任意强度的非负秩一作用 $pp^{\mathsf T}$，引入标准 $N$ 维高斯辅助向量 $H$。记 $t=|H|^2$，$L(t)=\log E_J e^{\sqrt t\, p\cdot X}$。给定 $H$ 后读出 $N-4$ 维投影 $z$，令 $A$ 为 $H$ 在这个子空间的投影，$x=t-|A|^2\ge t/2$。保持 $A$ 求 $t$ 的得分。按[真实可见表](background.md#可见表的得分)，给出 $z$ 后，四分量隐藏图的场为 $\sqrt x p_i\sqrt{1-|z_i|^2}$。若 $L_z(x)$ 为该图相对于无场的增压对数，得分为 $L_z'(x)-L'(t)$。故
$$
  E_{t,A}|\partial_t\log\rho(z;t,A)|^2
        =L''(t)-E_{t,A}L_z''(x)\le C_{B,S,N}(-L''(t)).
                                                                    \tag{9}
$$
确实在 (3) 中代入隐藏场。右端所需的 $w$ 按单调性换回 $w(\sqrt t\,p_i)$，再按 (1) 付费，使用 $x\ge t/2$。这不需要条件图的四阶在场为零以外仍由固定的零场数值上界。

因此若底图在任意共同方向的非负场下有[平均四轴重采的一致谱隙](margin.md#结论)，加上 $pp^{\mathsf T}$ 后仍有零场一致谱隙。证明完全按[低秩投影截断](gram.md#在给定-gram-阵后只用中间一部分方向)和[返回全图更新](background.md#回到全图更新)，用 (9) 控制整张可见表的得分。

例如 $B<4$ 且 $2B\le N$ 时，按[删点递推](../../../ising-to-o-n/work/phase-diagram/walk.md#删点)，可用
$G=\frac14(I-J/4)^{-1}$ 给出 (2)，底图则补对角 $BI$ 用[真实谱顶比较](ceiling.md)。这包括五分量的 $B=5/2$。也可用更好的四分量自避路上界检验 (2)，不要求度数有界。
