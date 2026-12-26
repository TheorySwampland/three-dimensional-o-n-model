# 任意外场的六个半空间与二荷上界

**研究推导，待复核。** 取三维自由 $\beta_\chi$ XY，假设[非零全格距极限](../normalization.md)。采用[弱磁化平面](layer.md)的 $g_r=a_r^2,b_r$，$\Gamma_r=r^3 b_r$。记 $W_R$ 是 $Q_R=[-R,R]^3$ 外全正固定时的中心磁化，取
$$
               w=W_{\lfloor R/2\rfloor},
          \qquad 1\le s\le R/20,\qquad w\le\epsilon_0 a_s .
$$
$\epsilon_0$ 是充分小的固定常数。允许按 $w$ 选择 $s$。在任意有限自由子图，普通边可任意削弱，非负纵场 $h$ 支在 $Q_R$ 以外。对 $x,y\in Q_{\lfloor R/4\rfloor}$，$|x-y|_\infty\ge r$，$1\le r\le s$，有
$$
   \boxed{\begin{aligned}
           U_x=\langle z_x^2\rangle_h&\le C w^2 b_r/g_r,\\
           \langle z_x^2\bar z_y\rangle_h &\le C w b_r .
   \end{aligned}}                                                   \tag{1}
$$
对任意该内部区域中的边长 $r$ 立方体 $Q$、任意该区域的 $y$，取[单份实色路](../arm/vacuum.md#记号与抽路)，$T_x=1-p_x^2$ 为该路在点上的绝对时间，$D_Q=\sum_{x\in Q}T_x$。所有 $k\ge1$ 还有
$$
   \boxed{\qquad
           \int D_Q^k\, d\mu_{yh,h}\le C_k w\Gamma_r^k .
   \qquad}                                                         \tag{2}
$$
下标 $yh,h$ 的第二端为纵场本身，总质量 $m_y=\langle X_y\rangle_h$。这里没有把 $w$ 换成任意小的 $m_y$。该估计不要求起点平滑或在 $Q$ 中，也允许原图仅在 $Q$ 外某些位置接到场。附加的硬钉层可用有限场极限。

## 通过一个中间端换位

有限图记 $K(x,y)=\langle Y_xY_y\rangle_h$，
$$
    B_x(f,v)=\tfrac12\int T_x\,d\mu_{fv,h}.
$$
对于任意非负 $f,v$ 和一点 $z$，若 $K(x,z)>0$，有
$$
  B_x(f,v)
      \le 2\frac{K(x,v)}{K(x,z)} B_x(f,z)
           +2\frac{K(x,f)}{K(x,z)} B_x(z,v) .                      \tag{3}
$$
由[指定腿的矩阵估计](../arm/pairing.md#一枚访问点)，除以 $K(x,f) K(x,v)$ 后，左边为 $1-\langle u_f,u_v\rangle$，各 $u$ 范数不超过一。它等于平方距离的一半加两端范数平方亏损的一半，因此满足 (3)。若一端分母为零，左边原量本身为零。

另有
$$
       4 B_x(h,y)\le \langle z_x^2\bar z_y\rangle_h
                \le 4 B_x(h,y)+U_x m_y,
       \qquad B_x(h,h)=U_x.                                       \tag{4}
$$
这由[一枚带场的普通腿](planar.md#返回一个标记)的实际配偶分类及[同点切口](../arm/pairing.md#一枚访问点)。当 $z,y$ 到 $x$ 至少相距 $r$，逐路撤去纵场，再以 Ginibre 恢复全格零场三点，得到
$$
                     B_x(z,y)\le C b_r g_r                         \tag{5}
$$
由[逐腿反射 (1)](../../large-charge/pointmirror.md#荷二三点的逐腿反射与两盒乘积的无对数矩界)。这里只是两枚指定普通点的结论。

## 半空间之和

对 (1) 可按 Ginibre 先增边增场到全格
$$
    H=\sum_{j=1}^6 h_j,\qquad h_j=t\mathbf1_{S_j},
$$
其中 $S_j$ 为六个外半空间，例如 $\{x_3\ge R+1\}$，$t$ 大于原场最大值。场仍接到同一枚自由点。现在用 $K,B$ 表全格 $H$ 的值。在 $Q_{\lfloor R/3\rfloor}$ 上，磁化至多为 $w$。若 $z$ 在该区域且距 $x$ 为 $r$，
$$
    K(x,z)\ge \tfrac12 [G_0(x,z)-m_x m_z]\ge c g_r,
              \qquad  K(x,y)\le Cg_r\quad(|x-y|_\infty\ge r).
$$
首项用全格点积随正场增大及同号二点至多磁化乘积。

每个 $j$ 单独取中间端 $z=x+r e$，$e$ 为与该半空间边界平行的一条坐标轴。于是
$$
    B_x(h_j,z)\le B_x^{h_j}(h_j,z)
           \le \tfrac14\langle z_x^2\bar z_z\rangle_{h_j}\le C w b_r .
$$
第一步按[逐路撤场](../arm/vacuum.md#记号与抽路)仅撤其余五组场。给定任一削弱表，配分比随所撤场增大不增，直接微分用 Ginibre 即可。第二步为 (4)，末步是[一枚场腿的无对数估计](planar.md#从一枚真实场腿消去二荷上界的对数)。把它与 (5) 代入 (3)，注意 $K(x,h_j)\le m_x\le w$，即得 $B_x(h_j,y)\le C w b_r$。对 $j$ 求和，
$$
                        B_x(H,y)\le C w b_r .
$$
现在取 $|x-y|_\infty=r$，由[一次换腿](../arm/transfer.md#有限图的换腿)，
$$
             U_x K(x,y)\le 2m_x B_x(y,H)\le C w^2 b_r .
$$
除以 $c g_r$ 即为 (1) 第一行。回到任意 $|x-y|_\infty\ge r$，(4) 及 $w^2\le C g_r$ 给第二行。所用开路比较都可先在自由有限盒对各端场的限制使用，再对每个固定普通端过极限。左边总场的 $B_x(H,y)$ 是局部磁矩 $\langle X_xY_xY_y\rangle_H$，故无须分开定义每个半空间在全格的路径测度。

另一个直接推论是，在全格单一半空间场中，任意内部 $x,y$ **即使不在同一水平层**也可用 (1)。它们还允许处在稍大的固定比例内盒，只须相应保留到外部的距离。

## 一枚平面外的普通腿

单个半空间场 $h_j$ 下，取与其边界平行的任意内部层。对互距至少 $\delta l$ 的 $k$ 枚双荷 $x_i$，都在该层一座边长 $l\le s$ 的内部方块内，另有普通腿 $y$ 和共同场腿 $\star$ 各一枚。$y$ 到各 $x_i$ 的距离至少为 $\delta l$，可在其它层。任意此类中性表有
$$
                          C(P)\le C_{k,\delta} w b_l^k .           \tag{6}
$$
要将[层内一枚真实场腿](planar.md#一枚特别端的费用)的递推用于此处，只需检查含 $y$ 的项。所有辅助点留在标记层。普通两腿若含 $y$ 而不含 $\star$，依旧付 $C g_l$。若与 $\star$ 相接，至多付 $w$。对双荷 $x_i$ 和普通腿 $y$、$\star$，(1) 给 $C_\delta w b_l$。对双荷 $x_i$ 和两枚普通负腿 $y,z$，用[实腿配偶分类](../arm/transfer.md#有限图的换腿)将两腿实际都直接配到 $x_i$ 的项以 (5) 控制。若只一枚直配，则余下的单独负腿最多付 $w$，另两条路合计由 (4) 及 (1) 至多付 $C_\delta w b_l$。若均无直配，至多付 $U_{x_i} w^2$。因此总计至多 $C_\delta b_l g_l$。所需的两个双荷各带辅助腿的基本估计仍在同一层上。用普通腿权 $a_l$ 和唯一场腿权 $w/a_l$，得到 (6)。辅助点均在距外界大于 $R/2$ 处，增大 (1) 的内部比例至 $1/3$ 即可覆盖。

## 回到任意给定的外部

把原场 $h$ 的各个点分配给包含它的一个外半空间，记分配所得为 $h^{(j)}$。对方块 $F$ 和任意互异标记，正测度有
$$
 \int\prod_{i=1}^k T_{x_i}\,d\mu_{yh,h}
     \le \sum_{j=1}^6
          \int\prod_{i=1}^k T_{x_i}\,d\mu_{y h^{(j)},h^{(j)}}.
$$
每项各自选取垂直于其法向的分层。固定该项，用[场路上的切口](planar.md#场路的固定阶矩)给 $y$ 和各标记赋复腿，末端补一枚 $\star$。从这时起才用 Ginibre 增边增场到全格单一半空间 $h_j$，并可用 (6) 控制分离项。这里不要求正场路径测度本身随普通增边而单调。于是层内边长 $r$ 方块的 $D_F$ 任意固定阶矩至多 $C_k w(r^2 b_r)^k$，见同文的分格，底层用原场总质量至多 $w$。对 $Q$ 的 $r$ 层作 Minkowski，再对六组场相加即得 (2)。若先有任意预给振幅，则把它吸入普通边和场，有限图以单位圆读数计算，绝对时间改为相应占用比例时同样适用。
