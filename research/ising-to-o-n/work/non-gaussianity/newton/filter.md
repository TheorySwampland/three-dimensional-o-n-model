# 在双角比较中选掉一侧的终窗

**研究推导，待复核。** [沿角桥的平方和](../continuation/budget/slow.md)有两个读法。这里从单点 $y$ 起读到一枚终窗 $F$，在当前角图里比较的第二份二点朝向终窗。这样读可以把离 $y$ 较远的响应变化归到二荷平方的尾和，在 $x=2$ 时尤其有用。关键是允许两份终窗不同。

## 在一张角图中

在有限零场铁磁 XY 图取正平方半径表 $r\le1$，每处自旋 $z_i$ 含实际半径。普通核 $G(u,v)=\langle z_u\bar z_v\rangle$，取两点 $k,y$ 和任意非负窗 $F$，置
$$
 \begin{aligned}
      t=r_k,\quad g=G(k,y),\quad h=G(k,F),\quad V=G(F,F),\\
      J=\langle z_k^2\bar z_y\bar z_F\rangle,\qquad
      L=\langle z_k^3\bar z_y\bar z_F^2\rangle .
 \end{aligned}
$$
则有绝对常数使
$$
                   \boxed{\quad J^2 h^2\le C\, t L g V .\quad}       \tag{1}
$$
这里没有 $h G(y,F)$ 加项，且常数不依赖窗的总权、直径或图的边强。也容许 $k=y$。

可先假设 $g,h>0$，其余情形由连通分量或连续性处理。令 $m_z=G(z,F)$。对每个 $\tau>0$，在
$$
       E_\tau=\{z:\ G(k,z)>0,\ 
                   \tau G(k,z)\le G(y,z)<2\tau G(k,z)\}
$$
上有
$$
  \left(\sum_{z\in E_\tau} F_z G(k,z)\right)^2
     \le \frac V\tau\sum_{z\in E_\tau}
           \frac{F_z}{m_z} G(k,z)G(y,z)
     \le C\,gV/\tau .                                             \tag{2}
$$
第一式用 Cauchy，第二式用[单档卷积 (2)](convolution.md#两种范数)，其权 $f_z=F_z/m_z$ 的算子范数至多一，分母为零时权置零。于是取 $T=C_0 g V/h^2$，$C_0$ 充分大，合计 $\tau=2^nT$、$n\ge0$ 可得
$$
   F'_z=F_z\mathbf1_{\{G(k,z)>0,\ G(y,z)<T G(k,z)\}},\quad
   G(k,F')\ge h/2,\qquad G(y,F')\le C_0g V/h .
$$
现在对 $z_k^2\bar z_y\bar z_F$ 和 $z_k\bar z_{F'}$ 用[两张角表的整数荷比较](../continuation/budget/response.md#同一张角图上的递推)，即逐对位置取和、差荷，再作 Cauchy。得到
$$
    J^2 h^2/4\le
       \langle z_k^3\bar z_y\bar z_F\bar z_{F'}\rangle\,
       t\langle z_k\bar z_y\bar z_F z_{F'}\rangle
        \le C\,t L\,[g V+h G(y,F')].
$$
末步只用 $F'\le F$ 及[角图四腿的两种配对](../../switch/identity.md#四个外腿)。代入刚才的第二份读数上界即得 (1)。

## 从初点向体窗读

三维零场最近邻单位球面，固定有限整数 $N\ge3$，取[偶周期磁化率端点](../../continuity/endpoint.md)的周期热力学极限。用[两点与体窗](../returnpath/triangle.md)的 $X_R,A^2=X_R/R^3,b_R,B_D=\max_{l\le D}(l/D)^3 b_l$，$F$ 非负、支在 $Q_{CR}$，高度至多 $C/(R^3 A)$。点 $y,k\in Q_{CR}$，$D=|k-y|_\infty\ge1$。记 $\lesssim_*$ 为可多付任意预给正幂 $R^\epsilon$。先给定 $R$，各式取充分大偶周期图上的热力学上极限。无 Wick 或纪录假设。

按原图抽一个平面的平方振幅 $a$，再以该条件角图的未归一质量读一条从 $y$ 到 $F$ 的普通桥。令 $r$ 为从 $a$ 扣去前段实际时间的表，沿途观察 $G_r(y,F)$。每段停留内以实际时间 $s$ 为参数，位置记作 $I_s$。则
$$
 \boxed{\quad
   \mathbb E_a\int d\mu^a_{yF}
     \int_{I_s=k}\!\!\left(-\frac{d}{ds}G_r(y,F)\right)ds
          \ \lesssim_*\ B_D^2(\sqrt{B_R}+F_k).
       \quad}                                                      \tag{3}
$$
括号内逐份非负。若只在 $G_r(k,F)\le M$ 时读下降，则也有
$$
 \boxed{\quad
   \mathbb E_a\int d\mu^a_{yF}
       \int_{I_s=k}\!\!\mathbf1_{\{G_r(k,F)\le M\}}
                \left(-\frac{d}{ds}G_r(y,F)\right)ds
          \ \lesssim_*\ B_D^2(A M+F_k).
       \quad}                                                      \tag{4}
$$

用[带两种负腿的角导数 (3)](../continuation/budget/slow.md#固定终点和一根活动腿)，在 $k$ 的时间标记处切开，余段的质量为 $h$。由[两块染色](../traceaxis/color.md#一份公共的底层测度)，前段和当前平面平方振幅的测度可写成
$$
      d\Lambda=d\mu_{yk}(\omega)\,d\rho_q(r),\qquad q=\mathbf1-T^\omega ,
$$
即原物理图的 $y\to k$ 桥及余下球面图的平面平方振幅。故 (3) 的左边至多为
$$
                  C\int \big(Jh/t^2 + F_k gh/t\big)\,d\Lambda .     \tag{5}
$$
在 $\Lambda$ 下有
$$
 \begin{aligned}
       \int L/t^3 &\lesssim_* B_R B_D^2,\qquad
       \int J/t^2 \lesssim_* A B_D^2,\qquad
       \int g/t \lesssim B_D^2,\\
       \int g V &\lesssim_* B_D^2,\qquad
       \int g h/t \lesssim_* B_D^2 .                              \tag{6}
 \end{aligned}
$$
第一行在 $k$ 依次留有 $3,2,1$ 枚正腿，按[活动点的逆幂](../continuation/budget/response.md#消去任意固定次数的逆端点因子)即可去掉相应的 $t$ 分母。具体地，在 $k$ 将前段占时减半并置 $r'_k=(1+r_k)/2$，有向幂级数除去正外腿数次 $t$ 后仍逐项非负。逆 Jacobian 的访问重数按所引文放大一颗星再恢复，单点代价一致有界。此处负腿允许为每个固定的 $y$ 或各个窗位置，所需的是正腿都在 $k$，并不要求负腿相同。拼回前段并放开配对，前两项分别由[两根内边的窗费用 (1)](../returnpath/triangle.md)取 $n=2,c=2$ 和 $n=2,c=1$ 给出。末项是两根 $k,y$ 间的普通桥，直接用二荷的轴向上界。

为证第二行，$\int V^m d\Lambda$ 有任意固定阶一致上界。确实条件 Jensen 可换成 $|z_F|^{2m}$ 的余图矩。拼回前段只需在原图添一枚 $z_k\bar z_y$ 并放开配对，再用两端模长有界及[磁窗矩](../../phase-diagram/charge.md)。又 $g/t$ 一致有界，见[删一条有向边 (3)](../continuation/shift/angle.md#一张角图上从首达到平方)，$h\le\sqrt V$。故用第一行末项与 Hölder 即得，任意小幂可吸收由 $1-1/m$ 带来的损失，因为 $B_D\gtrsim D^{-3}$。

在 (5) 中用 (1)，得到
$$
       \int Jh/t^2\,d\Lambda
         \le C\left(\int L/t^3\,d\Lambda\right)^{1/2}
                \left(\int g V\,d\Lambda\right)^{1/2}.
$$
代入 (6) 即为 (3)。有 $h\le M$ 时直接用第一行第二项即为 (4)。

## 在上指数二的一列上

设 $x=\limsup\log_R X_R=2$，取 $X_R=R^{2-o(1)}$ 的一列，故 $A=R^{-1/2-o(1)}$。若另有 $p=\limsup\log_R(R^3 b_R)<7/5$，取
$$
             8/5<\beta<3-p,\qquad
             \frac{1-\beta/2}{2\beta-3}<\lambda<1 .
$$
$\beta$ 只是衰减幂。由 $B_D\lesssim D^{-\beta}$，(3) 对 $R^\lambda\le D\le CR$ 的合计至多为
$$
             C_\epsilon R^{\epsilon-\beta/2+\lambda(3-2\beta)}
                   + C_\epsilon R^\epsilon/(R^3 A)=o(A^2).         \tag{7}
$$
在任意 $R^\delta\le D\le CR$，$0<\delta<1$，按 (4) 即使只要求 $G_r(k,F)\le A D^\eta$，$\eta<2\beta-3$，这部分的合计仍为 $o(A^2)$。

例如取 $F=\mathbf1_{Q_R}/(R^3 A)$ 和 $y=0$，只在整路留在 $Q_{CR}$ 的事件上观察。$C$ 充分大时，此事件的未归一质量至少 $c A$。这可按[单桥的六面出盒](../twoplane/cut.md#总代价)逐腿使用，出盒至多 $C' g_R/(C A)$，$g_R\lesssim A^2$。于是初始响应 $G_a(y,F)$ 的积分至少 $c^2 A^2$，因为逐份不小于留盒桥质量，再作 Jensen。末值积分至多 $\langle z_y^2\bar z_F^2\rangle\lesssim_* B_R=o(A^2)$，这是同一表读两条桥。由 (7) 知这份下降必须主要发生在 $D<R^\lambda$，包括 $k=y$。这给出了近程集中条件，尚不足以推出 $p\ge7/5$。只对宏观距离使用 (3) 会漏掉这个问题。
