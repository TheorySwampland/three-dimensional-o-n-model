# 普通桥前后两组分量在同点的预测差

**研究推导，待复核。** 本页给出有限图恒等式和三维可积二荷纪录上的下界。按一根轴与其余各轴分组，两个预测在同一个点相遇。一根轴一侧正是随机振幅下的 Ising 条件二点。每个方向的空间梯度能量至多为外窗二点，但同点的前后预测差必须有很大的总量。尚无与此下界矛盾的上界。

## 两组条件二点

有限连通图、零外场、单位球面自旋，边作用为 $J_{ij}s_i\cdot s_j$，只保留 $J_{ij}>0$ 的无向边。令 $w_{ij}=J_{ij}/2$，无边时为零。下文的双重和按有向点对求和。记 $V(i,j)=2\langle s_i^1s_j^1\rangle$。取整数 $m,n\ge1$，$m+n=N$。前 $m$ 色的平方半径为 $q_i$，其余 $n$ 色为 $1-q_i$。在整个表 $q$ 给定时两组相互独立，各自在实际半径上取同一图的铁磁律。令
$$
 B_m(q)=\prod_i\frac{q_i^{m/2-1}}{\Gamma(m/2)}
       \int\exp\!\left(\sum_{\{i,j\}}J_{ij} X_i\cdot X_j\right)
                                           \prod_i d\sigma_m(u_i),
              \qquad X_i=\sqrt{q_i}\,u_i ,
$$
其中 $\sigma_m$ 为 $S^{m-1}$ 上的均匀概率，$m=1$ 时是均匀两点分布。$q$ 的概率为
$$
          d\mu(q)=\frac{B_m(q) B_n(1-q)}{B_N(\mathbf1)}\,dq ,
                         \qquad 0<q_i<1.
$$
这是各点独立球面先验的 Beta 分拆再加边权。

取非负非零终窗 $f$ 及 $g=h f$，其中 $h$ 是实表，$|h|\le1$。记
$$
     a_i=V_q^m(i,f),\quad b_i=V_{1-q}^n(i,f),\qquad
     K_i^+=\frac{V_q^m(i,g)}{a_i},\quad
     K_i^-=\frac{V_{1-q}^n(i,g)}{b_i},\quad D_i=K_i^+-K_i^- .
$$
这里 $V_q^m(i,f)=2\langle X_i^1 X_f^1\rangle_{m,q}$，其它同理。两份分母在开立方体上严格正，且 $|K_i^\pm|\le1$，由普通球面配对或条件符号 Ising 展开可知。记
$$
     \sigma_i=a_i b_i,\qquad
     \mathcal D(\theta)=
      \int \sum_{ij}w_{ij} b_i a_j(\theta_i-\theta_j)^2\,d\mu ,
          \qquad \theta\text{ 为任意实表}.
$$

有以下三式。第一式及交换 $a,b$、交换正负号后的式子都成立。
$$
 \boxed{\quad
  \int\left[
    \sum_{ij}w_{ij} b_i a_j(K_j^+-K_i^+)^2
         +\sum_i f_i b_i(h_i-K_i^+)^2\right]d\mu
             = V(f,fh^2)-\int\sum_i f_i a_i(K_i^+)^2 d\mu .
 \quad}                                                           \tag{1}
$$
写 $\mathcal W=V(f\theta,g)-V(f,\theta g)$。则
$$
 \boxed{\quad
 \left|2\mathcal W-
    \frac12\int\sum_{ij} w_{ij}(\theta_i-\theta_j)
                         (b_i a_j-b_j a_i)D_i\,d\mu\right|
               \le \sqrt{\mathcal D(\theta)V(f,fh^2)} .
 \quad}                                                           \tag{2}
$$
第三式的常数只依赖 $N$、最大度及 $\sup_i\sum_jJ_{ij}$，
$$
 \boxed{\quad
    |\mathcal W|^2\le C\,\mathcal D(\theta)
       \left[V(f,fh^2)+\int\sum_i \sigma_i D_i^2\,d\mu\right].
 \quad}                                                           \tag{3}
$$
特别第三式没有付任何单点半径的负矩。$m$ 或 $n$ 为一时也适用。

## 时间方向和空间方向

单组有精确微分式
$$
     \partial_{q_i}(B_m a_i)
                       = B_m\left(f_i+\sum_j w_{ij} a_j\right).
                                                                    \tag{4}
$$
例如对所有半径平方取 Laplace 变换。令 $L$ 为对角元 $t_i$、非对角元 $-w_{ij}$ 的实对称矩阵，$t_i$ 都充分大。极坐标还原到 $\mathbb R^{m}$ 后，$B_m$ 的变换是 $\det(L)^{-m/2}$，$B_m a_i$ 多乘 $(L^{-1}f)_i$。因为 $B_m a_i$ 在 $q_i=0$ 趋零，(4) 正是 $LL^{-1}f=f$。各函数由有限图的指数型界可作变换和逆向唯一性，所有坐标严格为正时均光滑。边界零值也由 $X_i$ 的奇偶性直接给出 $B_m a_i=O(q_i^{m/2})$，这里其它坐标固定。

由 (4)，记 $\mu'$ 为概率密度，有
$$
 \begin{aligned}
  \partial_{q_i}(\sigma_i\mu')&=\mu'\left[
       f_i(b_i-a_i)+\sum_jw_{ij}(b_i a_j-a_i b_j)\right],\\
  \partial_{q_i}K_i^+
       &=\sum_j w_{ij}\frac{a_j}{a_i}(K_j^+-K_i^+)
                              +\frac{f_i}{a_i}(h_i-K_i^+).
 \end{aligned}                                                     \tag{5}
$$
对负号交换 $a,b$ 并把第二行左侧改成 $-\partial_{q_i}K_i^-$。因而从 $i$ 沿 $q_i$ 递减的时间读时，正号预测按速率 $w_{ij}a_j/a_i$ 换到 $j$，按速率 $f_i/a_i$ 终止并读 $h_i$。反向用 $b$ 及相反的半径变化。这里的能量计算只用微分式。

将 $\partial_{q_i}[\sigma_i\mu'(K_i^+)^2]$ 积分求和，用 (5) 后在一项中交换 $i,j$，配方即得 (1)。各坐标的两端边界均为零。展开后的绝对值由 $\mu'$ 乘有界量控制，因为 $a_i$ 或 $b_i$ 的分母已约去。再将 $\partial_{q_i}[\sigma_i\mu' K_i^+]$ 乘 $\theta_i$ 积分求和，得
$$
    \mathcal W=\int\sum_{ij}w_{ij} b_i a_j
                           (\theta_i-\theta_j)K_j^+\,d\mu .
$$
这里 $\int a_i\,d\mu=\int b_i\,d\mu=V(i,f)$，分子 $g$ 同理。负号方向给同一式，交换 $i,j$ 后右端的 $K_j^+$ 换成 $-K_i^-$。相加，再用
$$
 K_j^+-K_i^-=
   \tfrac12[(K_j^+-K_i^+)+(K_j^--K_i^-)]+\tfrac12(D_i+D_j).
$$
两份梯度用 (1) 及 Cauchy。最后两项中对含 $D_j$ 的那项交换 $i,j$，得到 (2)。

## 靠近零半径的速率

首先有
$$
     \frac{f_i+\sum_j w_{ij}a_j}{a_i}\le C/q_i,\qquad
     \frac{f_i+\sum_j w_{ij}b_j}{b_i}\le C/(1-q_i).                  \tag{6}
$$
这里仍允许常数依赖最大度。确实左侧第一项是 $\partial_{q_i}\log(B_m a_i)$。按所有边和各实色的幂展开，在这份非负积分中取总度数 $d_i$，含两个有编号的外腿中落在 $i$ 的部分。则
$$
    q_i\partial_{q_i}\log(B_m a_i)=m/2-1+\tfrac12\mathbb E d_i .
$$
总度至少为二，因为必有一枚在 $i$，且各色都须偶数。固定外腿位置、单位方向各坐标的绝对值及各色边数的奇偶，满足条件时每条边每个色的副本数独立，分布为均值至多 $J_{ij}$ 的 Poisson 数条件于奇偶。见[移动实标签的计数](../twoplane/current.md#移动单个实标签)。所以 $\mathbb E d_i\le C$。这也给出第一项的下界 $m/(2q_i)$，第二项类似。

令 $s=q_i,\ \rho_i=\sigma_i\mu'$，其余坐标固定。用 (6) 和下界，在 $s\le1/2$ 有
$$
                   \frac{\partial_s\rho_i}{\rho_i}
                             \ge\frac{m}{2s}-C .
$$
对于 $s\ge1/2$ 反向使用。取光滑截断 $0\le\chi\le1$，在 $s\le1/4$ 为一，在 $s\ge1/2$ 为零。将上述不等式乘 $\chi D_i^2\rho_i$ 后积分，左边分部，边界为零。估计 $2|D_i\partial_s D_i|\le mD_i^2/(4s)+4s(\partial_sD_i)^2/m$，吸收第一项。两端合起来得到
$$
  \int_0^1\rho_i\frac{D_i^2}{s(1-s)}\,ds
      \le C\int_0^1 \rho_i
                \left[D_i^2+s(1-s)(\partial_sD_i)^2\right]ds .
$$
将 (5) 的速率乘跳差先作 Cauchy，速率和用 (6)，再用正反两份 (1)，给出
$$
    \int\sum_i \sigma_i q_i(1-q_i)
                  (\partial_{q_i}D_i)^2\,d\mu\le 4C V(f,fh^2).
$$
以上分部也可先截在 $(\epsilon,1-\epsilon)$，极限时使用 $\rho_i=O(s^{m/2}(1-s)^{n/2})$ 及 $|D_i|\le2$。由 (6)，
$$
 \int\sum_{ij} w_{ij}(b_i a_j+b_j a_i)D_i^2\,d\mu
      \le C\left[\int\sum_i\sigma_i D_i^2\,d\mu+V(f,fh^2)\right].
$$
代回 (2)，对反对称项用 Cauchy 得 (3)。

## 三维中一个必须发散的量

取三维最近邻铁磁单位球面，固定有限 $N\ge3$，[偶周期磁化率端点](../../continuity/endpoint.md)。用[二阶变轴](../reconnect/torque.md#只用可积二荷纪录)的可积二荷牛顿尺度 $R$、非负非零光滑母窗 $F$ 及在其正区不恒定的实光滑紧支函数 $\vartheta$，将 $\vartheta$ 缩放至绝对值至多一。取
$$
       f_i=F(i/R)/(R^3\sqrt{g_R}),\qquad
       h_i=\theta_i=\vartheta(i/R),\qquad
       g_R=V(0,R e_1),\qquad b_R^2=\langle z_0^2\bar z_{R e_1}^2\rangle .
$$
这里 $z=s^1+\mathrm i s^2$。则对每个色数分拆都有
$$
 \boxed{\qquad
   \liminf_{\text{偶周期盒增大}}\int\sum_{i\in Q_{C_0R}}
                         a_i b_i (K_i^+-K_i^-)^2\,d\mu
                                    \gtrsim \frac1{R b_R}
                   \qquad(R\text{ 充分大}).
 \qquad}                                                            \tag{7}
$$
常数 $C_0$ 取到覆盖 $\vartheta$ 的格点支撑及其一步邻域。确实上面的 Hardy 估计只须用于这个盒里的 $i$，故 (3) 右边可只留这些点。$\mathcal W$ 先取热力学极限再送 $R$，趋于
$$
   -\tfrac12\iint F(x)F(y)|x-y|^{-1}
                        (\vartheta(x)-\vartheta(y))^2\,dx\,dy<0 .
$$
$V(f,fh^2)$ 保持有界。取两组各一根实轴，记为 $X,Z$，含 $\sqrt2$。由条件独立，
$$
         \int b_i a_j\,d\mu=\langle X_i X_f Z_j Z_f\rangle .
$$
故 $\mathcal D(\theta)$ 正是[二阶转角补偿项](../reconnect/torque.md#有限图等式)，在热力学极限中为 $O(R b_R)$。由[二荷轴值消失](../summable/charge.md)有 $R b_R\to0$，即得 (7)。

这个下界保留同一点给定两组半径后的两个比值。普通磁窗之间的 Wick 极限尚不能直接控制它们的差。式 (1) 只控制给定同一组半径时这个比值在相邻格点间的变化。
