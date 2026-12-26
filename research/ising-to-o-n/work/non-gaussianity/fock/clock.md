# 镜面线性预测等于跨面桥的最优占时矩比

**研究推导，待复核。** 在 W 和宽二荷纪录下，只用实际普通桥前两阶占时矩，就能读出线性预测丢失的方差。允许在每一张有限图上把整张镜面的非负权任意优化，包括集中在单点、稀疏散布及远离两端的权。用到[薄面钟](../replica/roughend.md#结论)及[同号预测](../../continuity/predict-ward.md#一任意共同的观测集)。最后给出一个有限图的三色判据。

## 结论

三维最近邻零场单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$ 先取偶周期热力学极限。假设 W，沿[磁链](../tensor/apply.md#结论)的宽二荷纪录共同子列，取 $3/2<\rho<2$。$G$ 是定标磁核，$\alpha$ 在本页始终指磁链系数。取 $S=\{x_1=0\}$，$\theta$ 为关于 $S$ 的反射，$f\ge0$ 为非零光滑紧支窗，支在开正侧。记
$$
    c=G(f,\theta f),\qquad p=(G*f)|_S,\qquad
    \ell=\sup_{a\in C_c^\infty(S;\mathbb R)}
                 \{2(a,p)-(a,G_S a)\}.
$$
括号按面元积分，$G_S$ 为 $G$ 限制在面上的卷积核。$\ell$ 是用极限磁场的整张平面迹作线性预测的方差。

在边长 $M$ 的偶环面取 $P=\{x_1=0,M/2\}$。以 $\mu$ 表从 $f$ 到 $\theta f$ 的[普通桥](../traceaxis/active.md#普通链的绝对时间)，两端的磁权分别为 $f(i/R)/(R^3\sqrt{g_R})$ 及其镜像，$g_R=\langle z_0\bar z_{Re_1}\rangle$ 取无限体积值。对 $v\in[0,\infty)^P$，写
$$
     L_v=\sum_{i\in P} v_i T_i,\qquad B(v)=\int L_v\,d\mu,\qquad
     D(v,w)=\tfrac12\int L_v L_w\,d\mu .
$$
这里 $T_i$ 为全程在 $i$ 的实际时间。定义
$$
      Q_{R,M}=\sup_{v\ge0}\big[2B(v)-D(v,v)\big]
             =\sup_{v\ge0}\frac{B(v)^2}{D(v,v)}
$$
并约定 $0/0=0$。则
$$
 \boxed{\qquad
       \lim_R\liminf_{M\to\infty} Q_{R,M}
         =\lim_R\limsup_{M\to\infty} Q_{R,M}
         =\ell\le c .
       \qquad}                                                       \tag{1}
$$
其中第一、第二个极限都在所给格距子列上取。也可只用零层。特别地，在归一跨面桥上按所有非负面权取最小的 $\mathbb E[L_v^2]/(\mathbb E L_v)^2$，只用非零均值，其极限恰为 $2c/\ell$。

若 $f(x)=b(x_1)d(x')$ 是非零的非负乘积窗，$c=\ell$ 当且仅当磁谱只有一枚质量。于是只需在**一个**这样的窗上找到一列非负面权，使上述归一比值的下极限不超过二，就能排除多质量。即便只有一枚质量，也还需另外排除正质量或处理牛顿分支。

## 固定的面权

写 $b_R^2=\langle z_0^2\bar z_{Re_1}^2\rangle$。对 $S$ 上连续紧支实函数 $u$，以 $[u]_R$ 表仅在零层取值 $u(i/R)/(R^2 b_R)$ 的表。先送 $M\to\infty$，再送 $R\to\infty$，由[薄窗的桥 (2)](../replica/roughend.md#结论)的前两阶矩，
$$
 \begin{aligned}
   B([u]_R)&\longrightarrow\alpha(u,p^2),\\
   D([u]_R,[w]_R)&\longrightarrow\alpha^2(up,G_S(wp)).
 \end{aligned}                                                       \tag{2}
$$
第二式用 $p_{\theta f}=p$，两个时序经对称化给同一值。有号权分正负。$\mu$ 的质量趋于 $c>0$。

在 $\ell$ 的定义中可只用连续紧支的非负 $a$。事实上，对任一非负光滑紧支 $\chi$ 和 $t>0$，在 $\operatorname{supp}\chi$ 上解
$$
          a=t\chi(p-G_S a)
$$
并在其它位置取零。先用正算子 $\sqrt\chi G_S\sqrt\chi$ 解出 $a/\sqrt\chi$。也可直接在连续函数上解出 $p-G_Sa$，因为截掉对角小邻域的核给紧算子，所去行和一致趋零，齐次方程只有零解。解满足 $a\ge0$。确实 $p-G_Sa$ 与非负面窗的配对，按[薄窗的桥 (2)](../replica/roughend.md#结论)是从 $f$ 到该面窗、加面势 $t\chi/\alpha$ 的非负质量。此处用的是面势的预解式，亦见[真面钟 (1)](../nullcone/face.md#面端和面钟)。

上式之解使 $2(a,p)-(a,G_Sa)-\int a^2/(t\chi)$ 达到最大，其中被除权为零处要求 $a$ 为零。对每一枚给定的有号光滑紧支测试，取 $\chi$ 在它的支撑上恒为一，送 $t\to\infty$ 即得所说限制。连续紧支函数可光滑逼近，因紧区行和有界。$p$ 连续严格正，故将 $u=a/(\alpha p)$ 代入 (2) 就得到 (1) 的下界，亦得 $\ell>0$。

## 一个任意格点与一份固定面权

给定面上紧集 $K$，记 $e_i$ 为单位点表。对 $i/R\in K$ 一致有
$$
 \begin{aligned}
   B(e_i)/b_R &=\alpha p(i/R)^2+o(1),\\
   D(e_i,[u]_R)/b_R&=\alpha^2 p(i/R)\,[G_S(up)](i/R)+o(1) .
 \end{aligned}                                                       \tag{3}
$$
每处误差均指先取热力学上极限。第一式也可由分离的三点直接读出。这里给出两式共同的平移证明，避免对第二枚标记在第一枚旁边的费用另取点态界。

先设 $u\ge0$。取 $i/R\to y$ 的任意子列，把两端、$u$ 及 $i$ 同时沿面平移 $z$，$|z|\le\epsilon R$，左边不变。两端仍互为镜像，平移后的 $f,u$ 可分别用所有 $\epsilon$ 范围平移的上下包络夹住。$f$ 的上下包络也可用光滑非负窗从外面夹住，取 $\epsilon\downarrow0$ 时一致趋于 $f$，保持原来的半空间间隙。固定这些界以后，按 $z$ 在面上半径 $\epsilon R$ 的圆盘均匀平均，用普通桥质量对各端及各权的非负多线性。$e_{i+z}/b_R$ 的平均正是[球质量界 (1)](../replica/roughend.md#结论)下的一份面钟，极限密度是以 $y$ 为心、半径 $\epsilon$ 的圆盘上的概率密度。对上、下界均可用 (2)，再送 $\epsilon\downarrow0$，由紧区核行和和连续性得到 (3)。对有号 $u$ 分开即可。

## 用固定权控制所有非负权

先说明一项逼近。对任意 $\epsilon>0$ 有实光滑紧支 $a$ 满足
$$
       \|G_Sa-p\|_\infty<\epsilon,\qquad
       (a,G_Sa)\le\ell+\epsilon.                                    \tag{4}
$$
用[平面谱公式 (5)–(7)](../continuation/ising/plane.md#一个正窗排除混合质量)的规范，$d^*k=dk/(2\pi)^2$，质量参数为质量的平方。写
$$
  r_\lambda=(|k|^2+\lambda)^{1/2},\qquad
  dm_k(\lambda)=\frac{d\nu(\lambda)}{2r_\lambda},\qquad
  U(k)=\int dm_k,\qquad
  F(k,r)=\int_0^\infty e^{-rt}\widehat f(t,k)\,dt .
$$
这里 $G$ 的三维谱为 $\int (|\xi|^2+\lambda)^{-1}d\nu(\lambda)$，$\widehat f$ 只在切向变换。没有接触项，由宽纪录的磁核界。$\int(1+\lambda)^{-1/2}d\nu(\lambda)<\infty$，因为 $G_S$ 在原点可积，具体把各 Yukawa 核在半径一的面盘积分再用 Tonelli 即得。故 $0<U(k)\lesssim 1+|k|^{-1}$ 于 $k\ne0$，$\widehat p=\int F(k,r_\lambda) dm_k$ 绝对可积。平面能量的 Fourier 乘子为 $U$。

取 $\widehat a=\widehat p/U$，先用光滑偶截断限制在紧环带内，得到 Schwartz 函数。截断扩张时，势按 Fourier 一次范数一致趋于 $p$，能量趋于 $\int|\widehat p|^2/U\,d^*k$。每个 Schwartz 函数还可在实空间截断到光滑紧支，仍按上述范数收敛。对 $\ell$ 的变分式配方即得
$$
          \ell=\int\frac{|\widehat p|^2}{U}\,d^*k,\qquad
          c=\int\!\int |F(k,r_\lambda)|^2\,dm_k\,d^*k ,
$$
以及 (4)。这也证明 $\ell\le c$。非负乘积窗时，在原点附近的非零切向频率上，$F$ 是非零因子乘严格递减的 Laplace 变换，故 Cauchy 取等要求 $\nu$ 只支在一枚质量。

若 $v\ge0$ 支在 $RK$，将 (4) 的 $\epsilon$ 取到小于 $\delta\min_K p$，固定 $u=a/(\alpha p)$。按 (3)，
$$
       D(v,[u]_R)\ge (1-\delta-o(1))B(v).
$$
这里没有要求 $v$ 的行和有界。由 $D$ 是 Gram 矩阵及 (2)，
$$
        \limsup_R\limsup_M
          \sup_{\operatorname{supp}v\subset RK,\,v\ge0}
               \frac{B(v)^2}{D(v,v)}
        \le \frac{\ell+\epsilon}{(1-\delta)^2}.
$$
送 $\delta,\epsilon$ 到零即可。这个证明对优化权用到了非负性，对固定的对照权允许带号。

最后取 $K$ 为面上半边长 $L$ 的正方形。桥要到达面上 $RK$ 以外的点，或到达相对层，必先接触六个坐标面 $x_j=\pm\lfloor LR\rfloor$ 之一，取 $L$ 大于源支撑所需的常数。各坐标面连同自己的相对层作反射面，记反射为 $\vartheta$。用 $h=f+\theta f$ 在它的同侧，按[同号预测 (1)](../../continuity/predict-ward.md#一任意共同的观测集)，从 $h$ 到 $h$ 的桥触及该反射面的质量不超过 $V(h,\vartheta h)$，因为条件于反射面后两侧独立同律。$V$ 使用本页相同的磁权。上界先取热力学和格距极限后为 $O_f(1/L)$，由 Yukawa 混合在无穷远的界。故若 $v'$ 是 $v$ 在 $RK$ 外的部分，
$$
    \frac{B(v')}{\sqrt{D(v,v)}}\le
              \sqrt{2\mu\{\gamma\text{ 到过上述六面之一}\}}.
$$
另有 $D(v-v',v-v')\le D(v,v)$。先用紧区结论再送 $L\to\infty$，即得 (1)。

## 三色形式

有限零场图由两份互为镜像的半图沿顶点集 $P$ 粘合。取三根正交内部轴，$X_i^a=\sqrt2\,s_i^a$，$X_f^a=\sum_i f_i X_i^a$，令
$$
    m_a=\mathbb E[X_f^a\mid s_P],\qquad
    Z_{ab}(v)=\sum_{i\in P}v_i X_i^aX_i^b .
$$
这里 $f$ 支在一侧内点，包含全部格点单位。用同样权的跨面桥，有
$$
 \boxed{\quad
    \|\mu\|-2B(v)+D(v,v)
      =\mathbb E\big[(m_1 Z_{12}(v)-m_2)(m_3 Z_{32}(v)-m_2)\big].
        \quad}                                                       \tag{5}
$$
事实上两侧给定面后独立同律。$B$ 用[球面一次切口 (2)](../tensor/cut.md#原格点恒等式)，两枚切口时从第一色出发只能先遇到 $12$，后遇到 $23$，在第三色结束。不能有留给真空的切口。即使两枚标签在同一点也一样，缩掉标签后，若落在同一次停留的两处，则恢复它们须在该次长度 $t$ 内按序选两次，给 $t^2/2$。若在不同次停留则给两次时长的积。两枚对称张量各有两种腿的认法，抵消新增两次配对的 $1/4$。故对位置求和给 $\int L_v^2\,d\mu/2$，证明 (5)。

式 (1) 表明，(5) 按非负权取下确界的极限正好为 $c-\ell$。现在的单点结果可由[单点 Beta 律](../armmass/sweep.md#指定一点的条件占时)读出。若 $P$ 只有一点且每条跨面桥都访问它，则上面的归一比值为 $2(N/2+1)/(N/2+2)<2$。对一般分隔集，每个点在访问后的时间虽仍有该律，还需控制不同点之间的联合访问。这里没有得到使 (5) 非正的普遍选权。
