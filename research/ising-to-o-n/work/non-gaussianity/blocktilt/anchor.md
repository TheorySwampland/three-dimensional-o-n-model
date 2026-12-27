# 宽纪录上给每枚真空圈留两处相隔的标记

**研究推导，待复核。** 取三维零场最近邻球面模型，固定有限整数 $N\ge3$。在偶周期磁化率端点 $\beta_*$，先取该温度的偶周期热力学极限。假设 W，取[混色的分离极限](../duplicate/mixed.md#混色的分离极限)的 $3/2<\rho<2$ 宽二荷纪录和共同子列，且
$$
 \begin{gathered}
    X_i=\sqrt2\,s_i,\quad z_i=s_i^1+\mathrm i s_i^2,\quad n=R^3,\\
    g_l=\langle z_0\bar z_{le_1}\rangle,\quad
    b_l^2=\langle z_0^2\bar z_{le_1}^2\rangle,\qquad
    b_l\lesssim (R/l)^\rho b_R\quad (1\le l\le R),\\
    b_R/g_R\longrightarrow c>0 .
 \end{gathered}
$$
用该极限的 $G,K,\alpha$。这里未假设 $K$ 或 $G^2$ 在原点附近可积。以下给出[反射复制](../plateau/mirror.md)所需的局部测度及连续性。

## 只在每圈有远对的地方取极限

按[指定真空圈 (2)](../insert/sample.md#真空圈的大小)在有限图取共同总时间为一的无色圈，含零步圈。置
$$
                   L_{\gamma,R}=(n b_R)^{-1}
                                   \sum_i T_i^\gamma\delta_{i/R}.
$$
在周期盒中取原点附近的代表。给定位置标签的分组 $\mathcal I=(I_1,\ldots,I_q)$，每组至少两枚。取正测度
$$
 \Lambda_{R,\mathcal I}
  =\mathbb E\sum_{\gamma_1,\ldots,\gamma_q}^{\ne}
       \prod_{a=1}^q
       \left[\delta_{L_{\gamma_a,R}}(dL_a)
                          \prod_{i\in I_a}L_{\gamma_a,R}(dx_i)\right].
                                                                    \tag{1}
$$
只在开集 $\mathcal U_{\mathcal I}$ 上读，即每组位置直径均严格为正。$L_a$ 的空间为局部有限正测度，取模糊拓扑。

再取共同子列，(1) 在位置的每个紧支连续截断下弱收敛到 $\Lambda_\mathcal I$ 的相应截断，截断支在 $\mathcal U_{\mathcal I}$ 内。若在第 $a$ 组增加一枚标记，则在原开集上，新的极限测度就是原极限测度乘 $L_a(dx_{\rm new})$。各位置的联合边缘对体积绝对连续，特别是不赋质量于任何位置重合。不同编号的顺序只用于指定分组。

记单圈两枚标记的极限为 $\Lambda(dL,dx,dy)$，则
$$
        \boxed{\qquad
          \int_L\Lambda(dL,dx,dy)=\frac N4 K(x-y)\,dx\,dy
                       \qquad (x\ne y).
        \qquad}                                                     \tag{2}
$$
由[有限图独立染色](../coloring/limit.md#给定颜色)，两枚标记取均值零、均方一的同一实色权后，只有同圈项留下，按分离二荷二点即得 (2)。不要求先实现整盒上的平方可和圈表，也无须排除 $L=0$ 的极限质量。

## 格距一致的树界

固定紧区和标记总数 $m$。在 (1) 的位置边缘上，每组指定时间循环次序。按[圈的切口](../permutation/vacuum.md#圈的测度)，每份这样的密度相对于 $\prod_i(n^{-1}\sum_{u_i}\delta_{u_i/R})$ 为 $(N/2)^q$ 乘一份[编号配对](../nullcone/diagram.md#指定配对)的 $\rho_{R,\pi}$。将每对标记的连续时间切开，按有向次序从第一枚出发，所得各段用同一张余表。格点位置可以相同，时间重合的集合为零。

在 $x_i=u_i/R$ 处有
$$
  \boxed{\qquad
      \rho_{R,\pi}\le C_m\prod_{ij\in\pi}
                                (R^{-1}+|x_i-x_j|)^{-\rho}.
      \qquad}                                                       \tag{3}
$$
这里各固定 $R$ 的周期体积先取充分大。具体在每个标记拆成的两根腿上分别编号，位置相同也给不同编号。对不同腿取距离
$$
            d_{ij}=(R^{-1}+|x_i-x_j|)^{\rho/2},\qquad d_{ii}=0 .
$$
因 $\rho/2<1$ 这是度量。按[给定一份配对](../splice/neighbor.md#给定一份配对)依距离合并连通分量，每次将两份已有顺序首尾相接，在最终顺序上用相邻距离的累加作实坐标 $t_i$。则 $d_{ij}\le|t_i-t_j|\le (2m)^2d_{ij}$。取
$$
 v(t)=(1+t^2,\mathrm i(1-t^2),2\mathrm i t),\qquad
 H=g_R^{-1/2}\sum_i v(t_i)\cdot s_{u_i}.
$$
双线性内积为 $2(t_i-t_j)^2$。由[普通增长 (1)](../twoplane/regular.md#结论)和轴值上界，任意两位置的普通二点至多 $C g_R (R^{-1}+|x_i-x_j|)^{-\rho}$，包括合点。故 $\langle H^2\rangle\le C_m$。由[单参数零方向估计](../symmetric/exponential.md#给每种访问次序自己的边权)，$\langle e^H\rangle\le \exp(\langle H^2\rangle/2)$。这里只用有限图的无零性及实配对非负。保留每腿恰一次并指定 $\pi$，所得项为
$$
                  (b_R/g_R)^m\,\rho_{R,\pi}
                              \prod_{ij\in\pi}(t_i-t_j)^2 .
$$
用 $c>0$ 即得 (3)。

在所取位置紧集，每圈有一条边的长度有正下界，删去该圈最长边后只留下树。取 $a>1$ 使 $a\rho<3$，对其余边用 (3) 的 $a$ 次幂从叶子起逐次积分，得关于格点体积的一致 $L^a$ 界。故任何两枚标记靠近的总质量一致趋零，位置极限绝对连续。每组再加任意固定数目的位置并限制在给定大盒，仍有同一结论，因原来的远对仍在。这就给出 (1) 下 $L_a$ 在每个紧区质量的任意固定阶矩界。用连续上包窗控制各盒质量，按紧盒穷竭和紧性对角选取，得到所述弱收敛。新位置可先用紧支连续窗测试，由高阶矩的一致可积性将有限图的加标记恒等式传到极限。因位置边缘绝对连续，有限盒及分片常值窗也适用。取限时可先在每个固定格距取热力学聚点，再逐格距对角选取充分大的周期图。

将循环次序分项也一并取极限。在互异位置上，[电阻界 (1)](../nullcone/tree.md#逐表的树和)及[逐图的割](screen.md#复制时的树)给出更贴近极限磁核的界。具体取 $\rho<\sigma<2$，置
$$
                     B(r)=\sup_{0<s\le r}(s/r)^\sigma G(s).
$$
则每个循环图的位置密度至多 $C_m\prod_{ij\in\pi}B(|x_i-x_j|)$。在分离紧集上按趋于各位置的格点表取上极限，再对小盒积分即可。以后只对连续极限图用这个界，格距上去碰撞用的是 (3)。

## 权的连续性

取相隔正距的闭有理盒 $A,B_0$。记
$$
        \lambda_{A,B_0}(dL,dx)
          =\int_y\mathbf1_A(x)\mathbf1_{B_0}(y)\,\Lambda(dL,dx,dy).
$$
给定 $\Lambda_{\mathcal I}$，将全部位置限制在两两相隔正距的各自有理盒内。取一枚标记 $x\in A$ 及其同圈另一枚 $y\in B_0$。这份限制测度向 $(L,x)$ 的投影相对于 $\lambda_{A,B_0}$ 有 $L^2$ 密度。

事实上在有限图上，固定大盒 $H_*$ 包含所有位置，令
$$
  S_{A,B_0,k}=\sum_\gamma L_{\gamma,R}(A)L_{\gamma,R}(B_0)
                                     (1+L_{\gamma,R}(H_*))^k .
$$
各固定高矩一致有界，展开后合并相同圈编号，每组仍带一对远标记。对第 $a$ 组选定两盒 $A_a,B_a$，令 $k_a=|I_a|-2$，第一组取上述 $A,B_0$。对限制测度上的 $|f(L_1,x)|$，先放开圈编号互异条件，再对第一圈的两枚标记及期望一起用 Cauchy，积分至多
$$
 \left(\int |f|^2\,d\lambda_{R,A,B_0}\right)^{1/2}
 \left(\mathbb E\left[
           S_{A,B_0,2k_1}\prod_{a>1} S_{A_a,B_a,k_a}^{\,2}
                  \right]\right)^{1/2}.
$$
对有界连续 $f$ 取极限，用 $L^2$ 对偶即得断言。因而对固定 $m$ 枚两两分离的标记，按各自单圈权作多线性积分时，对有限批 $\lambda_{A,B_0}$ 下的 $L^{2m}$ 逼近连续。只要将位置紧集按有限个互离小盒的积细分，再用 Hölder 即可。允许各权不同，另乘有界位置核。这个论证只用离开对角线的两点测度。

## 分层小盒的阶乘界

用[近乎等势的概率密度](screen.md#近乎等势的概率密度)的 $v_{m,z}(x)=v_m(x-z)$ 和 $A_m$，其中包络幂改为上面的 $\sigma$。该构造只用 $\sigma<3$、$r^\sigma G(r)\to0$ 及正 Yukawa 混合的导数估计，故该处 (2) 仍成立。写
$$
          t_z(L)=\frac{L(v_{m,z})}{\alpha A_m},\qquad
          T_{m,P}(L,x)=\int v_{m,z}(x)P(t_z(L))\,dz .
$$
有 $C=C(A,B_0)$，对所有充分大的 $m$ 及任意整数 $p\ge0$，
$$
       \boxed{\qquad
             \int T_{m,t^p}\,d\lambda_{A,B_0}\le C^{p+1}p! .
             \qquad}                                                \tag{4}
$$
用加标记恒等式，同圈有 $p+1$ 枚取 $v_{m,z}$ 的标记及 $y\in B_0$。$z$ 在固定紧区，$m$ 大后 $y$ 离其余位置都有正距。用[单圈树和 (2)](../nullcone/tree.md#逐表的树和)第二行，额外边从 $y$ 出发，合计至多 $C(p+1)$。每棵树以 $y$ 为根，从叶向上积。直接接 $y$ 的边各付常数，至少一条，其余至多 $p$ 条边各用行和界付 $C A_m$。这消去了分母的 $A_m^p$。再积 $y,z$ 并用树数至多 $(p+2)^{p+1}$ 得 (4)。这里无需 $G^2$ 在任意一座小盒中可积。
