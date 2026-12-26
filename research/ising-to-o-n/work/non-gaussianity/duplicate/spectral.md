# 用三腿核的特征值控制带场横向二荷

**研究推导，待复核。** 固定有限 $N\ge4$。在三维最近邻零场铁磁单位球面模型的[偶周期磁化率端点](../../continuity/endpoint.md) $\beta_*$，先取该温度的偶周期热力学极限。假设 W，取[可积二荷纪录](../harmonic/local.md#大窗和局部尺度)和[主磁窗](../largefield/row.md#结论)的共同子列。实场只用于生成旧桥。下面把[横向二荷积分有界](../harmonic/energy.md#横向二荷与已有资料)加强到内支的逐点密度一致可积。无需排除纯接触磁子列。

## 结论

主窗格盒记作 $RD$，$g=g_R,\ b=b_R$，用 $X^a=\sqrt2s^a$，$z=s^1+\mathrm i s^2$。用 $f$ 表主特征窗，支在格盒，$M=X^4_f$ 在原图零场方差一。写
$$
 \omega_i=R^{-3},\quad f_i=\omega_i F_R(i)/\sqrt g,\quad
      c\le F_R(i)\le C\quad (i\in RD),\qquad
      \tau^2=1-\langle M^4\rangle_0/3\to0 .
$$
加实场 $tM$，$t>0$，$t^2\tau$ 在固定的正紧区间内。每个 $R$ 用充分大的有限周期图逼近原图零场初值。约定 $G$ 是[零场磁链](../tensor/apply.md#结论)的连续磁核，$\alpha$ 为该处系数。以分片常值核表示格点核，$I$ 为任一固定内支盒，$\bar I\subset D$。则 $\langle z_i^2\bar z_j^2\rangle_t/b^2$ 在 $I^2$ 一致可积。因此结合[两次访问的极限 (1)](../harmonic/sharp.md#结论)，有
$$
 \boxed{\qquad
  \int_{I^2}\left[
   \frac{\langle z_i^2\bar z_j^2\rangle_t}{b^2}
                         -4\alpha^2 G(x-y)^2\right]_+\,dx\,dy
                        \longrightarrow0 .
       \qquad}                                                     \tag{1}
$$
这里 $i,j$ 分别为 $x,y$ 所在的格。由[留空轴读旧桥](field.md#额外的零方向)，第一项即按真实旧桥律 $\mathcal B(t^2/2)$ 取平均的实际余图零场二荷核除以 $b^2$。正部取在该平均之后。结论对所述剂量区间一致。

## 归一化的三个核

用[平移单腿](shift.md#只平移两处各一根腿)的有限图记号，令
$$
 \begin{aligned}
       V_{ij}&=V_{ij}(t)/g,& U_{ij}&=B_{i|j}(t)/(\sqrt g\, b),\\
       L_{ij}&=l_{ij}(t)/b^2,& K_{ij}&=K_{ij}(t)/b^2 .
 \end{aligned}
$$
以下无参数的矩阵均用 $\omega$ 作参考测度，范数 $\|\cdot\|_{\rm HS}$ 为核的二范数，$\|\cdot\|_{\rm tr}$ 为奇异值之和。以 $0$ 作上标时在零场读数。令 $F=\lim F_R,\ a=GF$，其中 $F_R$ 按[主窗收敛](../continuation/weight/apply.md#主窗的收敛)在二范数下取极限。在 $I^2$ 有
$$
 \begin{array}{lll}
  V,\ V^0\to G(x-y) &\text{于 }L^2,&
  U^0\to U_*(x,y)=\alpha G(x-y)a(y)\quad\text{于 }L^2,\\
  U\to U_* &\text{于 }L^1,&
  L,\ L^0\to 2\alpha^2 a(x)G(x-y)a(y)\quad\text{于 }L^1.
 \end{array}                                                        \tag{2}
$$
特别地，
$$
 \tfrac12\operatorname{tr}(V L)\to
       \alpha^2\int_{I^2}a(x)G(x-y)^2a(y)\,dx\,dy
                             =\operatorname{tr}(U_*^2),
         \qquad \int_{I^2}K\lesssim1 .                             \tag{3}
$$

说明所用的收敛。$V$ 用[横向磁核的平方差](../harmonic/strong.md#两次正分解)，$L$ 用[零场与带场双访 (1)](../harmonic/sharp.md#结论)。对 $U^0$，在[三腿转置和](trace.md#主窗上的应用)中有上界 $C(R/r)^\rho$，其中 $r=(1\vee|i-j|_\infty)\wedge R,\ 2\rho<3$。把
$$
       B_{i|j}(0)=\tfrac12\langle z_i z_f\bar z_j^2\rangle_0
$$
的窗腿展开到格点，逐项非负。沿 $F_R$ 几乎处处收敛的任意进一步子列，对分离标签用[磁链 (2)](../tensor/apply.md#结论)，对展开的腿用 Fatou，得到 $U_*$ 是逐点下极限的下界。[初图一访的积分极限](../continuation/link/response.md#读一条新桥的平均值)给出同样的总量，故负部和正部的积分都趋零。此处的积分极限只用一般分量的零场联合矩，测试从光滑权扩至内盒指示可用上述距离上界。$U^0$ 的平方一致可积也由该上界得到。

有场和零场的一访差，按[单桥带权变差 (2)](../largefield/row.md#在主窗上先读一条新桥)用一枚光滑钟覆盖 $I$。绝对差可先移入普通桥的积分，再将真端按 $\omega_i/\sqrt g\le C f_i$ 求和。此步对 $U$ 的第一变量还可以取整个主窗盒。再由[乘积误差 (10)](../harmonic/energy.md#两次访问的带权误差)，$V_{ij}L_{ij}$ 在 $I^2$ 一致可积，故由 (2) 得 (3) 第一式。第二式用同页 (3)。

## 内支的亏损算子范数

写 $H(h,h)=S_f(h,h)$，即[三腿转置和](trace.md#两个方向导数)中的原图亏损。对支在 $RI$ 的任意实表 $u$ 有
$$
       \boxed{\qquad H(\omega u/\sqrt g,\omega u/\sqrt g)
                    \le C_I \tau^2\sum_i\omega_i u_i^2 .\qquad}    \tag{4}
$$
这里 $\omega u$ 表逐点乘。设 $h=\omega |u|/\sqrt g$。由[两对变量的正性](../summable/average.md#两对变量的正性)，左边至多 $S(h,h;f,f)$。把 $f$ 分成固定有限个小立方体上的限制 $f_\nu$。对第二对用半范数三角及 Cauchy，只须估计各 $S(h,h;f_\nu,f_\nu)$。

小盒比 $I$ 至 $D$ 边界的距离小得多。对每一小盒，有至少 $c_I R^3$ 个平移可将该小盒及 $RI$ 同时移到主窗格盒内。按原零场的平移不变性，取这些平移 $v$ 的均值。每次有 $0\le f_{\nu,v}\le C f$。对第二对用逐项非负，得
$$
   S(h,h;f_\nu,f_\nu)\le C\,\mathop{\rm avg}_v S(h_v,h_v;f,f).
$$
对每对格点 $i,j$，平移平均的 $h_v(i)h_v(j)$ 由 Cauchy 至多 $C_I f_i f_j \sum_k\omega_k u_k^2$。现在对第一对用逐项非负，得到 (4)。分成小盒后再移动避免了扩大整份主窗，也不需要比较两个半径上的磁亏损。

## 三腿核分成两项

沿用[两个方向导数 (2)](trace.md#两个方向导数)的 $Z(p,q),\gamma_j(p,q)$。取 $\lambda=t/\sqrt2$，所有偏导在 $p=q=\lambda f$ 读。置
$$
 \begin{aligned}
 U_{ij}&=P_{ij}+Q_{ij},\\
 P_{ij}&=\frac{\lambda b_j(t)}{2 b\sqrt g}
                               \partial_{p_i}\log\gamma_j\ge0,\\
 Q_{ij}&=-\frac{\lambda b_j(t)}{2 b\sqrt g}
                               \partial_{q_i}\log\gamma_j\ge0.
 \end{aligned}                                                       \tag{5}
$$
以下要用
$$
 \boxed{\qquad
   \sup_{j\in RI}\sum_{i\in RI}\omega_i U_{ij}^2\lesssim1,\qquad
   \|P-U^0\|_{\rm HS}\to0,\qquad
   \|Q\|_{\rm tr}\lesssim\tau^{-1}.
             \qquad}                                               \tag{6}
$$
第一式直接由[方向导数界 (3)](trace.md#两个方向导数)得到。确实对 $u\ge0$，取 $h=\omega u/\sqrt g$，用 (4)、$\lambda^2\tau\lesssim1$ 和 $b_j(t)\le b_j(0)\lesssim b$，有
$$
       \sum_i\omega_i u_i U_{ij}\lesssim
                 \sum_i\omega_i u_i U^0_{ij}+\|u\|_2\lesssim\|u\|_2 .
$$
最后一步用 $U^0$ 的逐列平方和界。

为证第二式，记 $\delta_j=1-b_j(t)/b_j(0)$。由 (2) 所用的一访差在第一变量取整个主窗以及[内支的 $b_j(0)\gtrsim_I b$](trace.md#主窗上的应用)，$\sum_{j\in RI}\omega_j\delta_j\to0$。沿用上面的 $h$，设
$$
       A=\lambda\sqrt{H(h,h)},\qquad
       B=\frac{B_{h|j}(0)}{\lambda b_j(0)} .
$$
在[异组导数比较 (4)](trace.md#两个方向导数)中保留原分母的 $1-\delta_j$，对 $r>0$ 得
$$
   \frac{\lambda b_j(t)}2\,\partial_{p_h}\log\gamma_j
       \le \frac{\lambda b_j(0)}{2r}
                 (1+rA)(2rB+r^2 B^2+\delta_j).
$$
取 $r=\sqrt{\delta_j}/(A+B)$，退化情形用极限。右侧至多
$$
 B_{h|j}(0)+C\sqrt{\delta_j}\left(
                   B_{h|j}(0)+\lambda^2 b_j(0)\sqrt{H(h,h)}\right).
$$
除以 $b$，对非负 $u$ 用 (4) 及二范数对偶性，得 $\|(P-U^0)_+\|_{\rm HS}^2\lesssim\sum_j\omega_j\delta_j\to0$。

另一方面，固定 $p=\lambda f$ 时 $\gamma_j(p,s f)=\lambda^2 b_j(\sqrt{2\lambda s})$，由总荷配平得到。写 $b_j(\sqrt x)=\psi_j(x)$。[同号交错的凸性](../continuation/space/pole.md#一访的损失)给 $-x\psi'_j(x)\le\psi_j(0)-\psi_j(x)$，故由 (5)
$$
       0\le\sum_{i\in RD}\omega_i F_R(i)Q_{ij}
          =-\lambda^2\psi'_j(t^2)/b
          \le (b_j(0)-b_j(t))/(2b).
$$
因此 $Q\to0$ 于 $L^1$，而 $P-U^0\to0$ 于 $L^1$。负部的平方由 $(U^0)^2$ 控制。这证明 (6) 第二式。

## 同号导数允许有号窗

对任意实 $h$ 有
$$
       \left|\partial_{q_h}\log\gamma_j\right|
                        \le 4\lambda\sqrt{H(h,h)} .                 \tag{7}
$$
先取严格正源。令 $Z_0=Z,\ Z_1=\partial_{q_j}Z$，记 $J_k=-\partial_q^2\log Z_k$ 为矩阵，$m_k=\partial_{q_j}\log Z_k$。由[两组独立正源的三阶符号 (2)](../continuation/decay/one.md#两种荷源独立变化)及其齐次稳定证明，
$$
       J_k\succeq0,\qquad J_k(j,j)^{1/2}\le m_k,\qquad
       |\partial_{q_h}\log m_k|\le\sqrt{J_k(h,h)} .
$$
确实该证明对加一枚同号微分仍适用，反演另一组源，齐次稳定多项式作本组微分保持齐次稳定。第二式用 $\partial_{q_j}^2 Z_k\ge0$，第三式用矩阵 Cauchy。又
$$
   |\partial_{q_h}^2 m_0|\le6J_0(h,h)\sqrt{J_0(j,j)},\qquad
   J_1(h,h)=J_0(h,h)-\partial_{q_h}^2\log m_0
                       \le 8J_0(h,h).
$$
因 $\gamma_j=m_0m_1$，其对数导数模至多 $(1+\sqrt8)\sqrt{J_0(h,h)}$。再由同号三阶符号将 $q$ 降至零，得 $J_0(h,h)\le\lambda^2 H(h,h)$。取极限覆盖零权位置，证得 (7)。

在 $RI$ 上定义向量 $v_i$ 使 $(v_i,v_k)=H(\mathbf1_i,\mathbf1_k)/g$，$\mathbf1_i$ 为点指标。因 $0\le H(\mathbf1_i,\mathbf1_i)\le V_{if}(0)^2\lesssim g$，各向量范数有界。由 (5)、(7)，对每个 $j$ 可取范数有界的 $w_j$ 使
$$
                         Q_{ij}=\lambda^2(v_i,w_j).
$$
这是在 $v_i$ 的线性张成上延拓一个有界线性泛函。这里要用有号窗以取得等号。将两组向量视为两个 Hilbert–Schmidt 算子，范数平方分别是 $\sum_i\omega_i\|v_i\|^2,\sum_j\omega_j\|w_j\|^2$，均有界。乘积的迹范数因而至多 $C\lambda^2$，完成 (6)。

## 特征值的两段估计

令 $\xi_k$ 为 $U$ 的特征值，按模递减，$s_k(A)$ 为任一矩阵 $A$ 的奇异值，均按重数并在尾端补零。本节将得到
$$
             \limsup_R \operatorname{tr}(U^2)
                           \le\lim_R\tfrac12\operatorname{tr}(V L).
                                                                    \tag{8}
$$
矩阵 $U$ 可以不对称。关键是用特征值估计转置配对，避免要求 $L$ 本身在平方范数下紧。

记 $k_i=\sum_{j\in RI}\omega_jK_{ij}$。以门槛 $m_R\to\infty$ 取 $A_R=\{i\in RI:k_i\le m_R\}$。由 (3)，去掉的 $\omega$ 质量趋零。由 (6) 第一式，
$$
  \sum_{i\in RI\setminus A_R,\, j\in RI}\omega_i\omega_j U_{ij}U_{ji}
           \le C\sqrt{\omega(RI\setminus A_R)}\to0 .
$$
因此计算左侧迹可将所有矩阵压缩到 $A_R$。以下特征值和奇异值也取压缩后者，仍用原记号。$K$ 对称非负，故 $\|K\|_{\rm op}\le m_R$。

由[两次时间标记](../largefield/row.md#在第二根轴上保留一批场路)，实随机变量
$$
       Y_i=X_i^1/\sqrt g,\qquad D_j=X_j^1 X_j^4/(tb)
$$
在此实场下的联合 Gram 核为
$$
               \begin{pmatrix}
                  V&U\\ U^\top &(L+t^{-2}K)/2
               \end{pmatrix}\succeq0 .
$$
把 $D_j$ 投影到 $Y_i$ 的张成可写 $U=V^{1/2}C$，$C^*C\preceq (L+t^{-2}K)/2$，即使用 $V$ 的广义逆平方根。交换两个因子的次序不改变特征值。对 $C V^{1/2}$ 做复 Schur 三角化，把模最大的 $n$ 个特征值放在前面，对应前 $n$ 列的空间投影为 $E$。则
$$
 \begin{aligned}
   \sum_{k\le n}|\xi_k|^2
    &\le \operatorname{tr}(E V^{1/2} C^* C V^{1/2}E)\\
    &\le\tfrac12\operatorname{tr}(V L)
                         +\tfrac12 t^{-2}m_R\sum_{k\le n}s_k(V).
 \end{aligned}                                                       \tag{9}
$$
这里 $L$ 半正定，因为它是桥的时间向量外积的积分。压缩后的 $\operatorname{tr}(V L)$ 也至多是压缩前的，因两核逐项非负。

固定 $A>0$，取 $n=\lceil A/\tau^2\rceil$，维数不够时补零。由 (2)，
$$
                  \tau\sum_{k\le n}s_k(V)=o_A(1).
$$
确实压缩前 $V$ 在 Hilbert–Schmidt 范数下收敛，可用固定秩部分和范数任意小的余项逼近，压缩不会增大这两部分的奇异值。固定秩部分付 $O(\tau)$，余项用 $\tau\sqrt n$ 乘其 Hilbert–Schmidt 范数即可。因此可取 $m_R$ 充分缓慢趋于无穷使 (9) 末项也趋零。

对其余特征值，回到 $U$ 本身的复 Schur 三角化。由 (2)、(6)，$P$ 在 Hilbert–Schmidt 范数下收敛。给定 $\epsilon>0$，可将 $P$ 分成迹范数至多 $C_\epsilon$ 的固定秩部分和 Hilbert–Schmidt 范数至多 $\epsilon$ 的余项，压缩后仍成立。在这组基上取对角元，得
$$
       \xi_k=c_k+e_k,\qquad
       \sum_k |c_k|\le C_\epsilon+C/\tau,\qquad
       \sum_k|e_k|^2\le\epsilon^2 .
$$
确实 $c$ 用固定秩部分加 $Q$，对角元绝对和至多为迹范数。去掉 $|c_k|$ 最大的 $n$ 项后，余下的 $c$ 平方和至多 $(C_\epsilon+C/\tau)^2/n$。若改为去掉 $|\xi_k|$ 最大的 $n$ 项，余下的 $\xi$ 平方和只会更小，故
$$
          \sum_{k>n}|\xi_k|^2\le
             2\epsilon^2+2(C_\epsilon+C/\tau)^2/n .
$$
结合 (9) 和 $\operatorname{tr}(U^2)=\sum_k\xi_k^2\le\sum_k|\xi_k|^2$，先取格距极限，再令 $\epsilon\downarrow0,\ A\to\infty$，得到 (8)。

## 排除转置乘积和二荷的集中

恢复整个 $I$。由 (2)，逐项非负的 $U_{ij}U_{ji}$ 依测度收敛到 $U_*(x,y)U_*(y,x)$。由 (3)、(8)，这些核的积分上极限至多为极限核的积分。故
$$
       U_{ij}U_{ji}\to U_*(x,y)U_*(y,x)
                               \qquad\text{于 }L^1(I^2).
$$
除去[二臂异常点对](../onset/exception.md#结论)，由[平移量的逐点优化 (1)](trace.md#平移量可随点对选取)，
$$
                 K_{ij}\lesssim L_{ij}V_{ij}+U_{ij}U_{ji}.
$$
右端两项都一致可积，异常集合上的 $K$ 总量趋零。遂得 $K$ 在全内支盒上的一致可积性。最后由[两条桥各一访的极限 (1)](../harmonic/sharp.md#结论)及[逐点判别式](field.md#两处位置)即有 (1) 所写正部依测度趋零，从而积分趋零。整个证明只使用了同一份真实带场律的格点矩。
