# 指定格点起步的二荷占据下尾

**研究推导，待复核。** 三维 $\beta_\chi$ 零场自由 XY，假设[非零全格距磁场极限](../normalization.md)。把[体窗的真实路占据下尾](../arm/lower.md)用于确定的两枚端点，容许端距任意大。与[多级磁窗损失](root.md)一样，移动起点时须让未来的各个较大窗保留。这里改读有界的二荷函数，利用余图的振幅正关联逐次扣除反射时丢失的部分。

## 结论

记 $K(z)=\langle z_0^2\bar z_z^2\rangle_\infty$，$z_i=e^{\mathrm i\theta_i}$，$b_l=\sqrt{K(le_1)}$，$Y_l=\sum_{i\in Q_l(0)} K(i)$，$\Gamma_l=l^3 b_l$，$Q_l(v)=\{i:|i-v|_\infty\le l\}$。$G(x,y)=\langle\sin\theta_x\sin\theta_y\rangle_\infty$ 取单分量。两端 $x,y$ 确定，$\mu_{xy}$ 为[实色横向路](../arm/vacuum.md#记号与抽路)，在零场自由盒内取样，先固定端点及各窗，再送自由盒增大。记 $T_i=1-p_i^2$ 为这条路的绝对时间，$D_C=\sum_{i\in C}T_i$。

取 $1\le r\le s\le |x-y|_\infty$。有固定 $c,C>0$ 使
$$
 \boxed{\qquad
    \limsup_{\rm box}
       \mu_{xy}\{D_{Q_s(y)}\le\Gamma_r\}
          \le C G(x,y)\,[1+\log(Y_s/Y_r)]^{-c}.
 \qquad}                                                         \tag{1}
$$
若[二荷维数](../pole/exponent.md) $D_2<3/2$，则对 $0<z\le1$，
$$
 \boxed{\qquad
   \limsup_{\rm box}
       \mu_{xy}\{D_{Q_s(y)}\le z\Gamma_s\}
          \le C G(x,y)\,[1+\log(1/z)]^{-c}
                   \qquad (z\Gamma_s\ge1).
 \qquad}                                                         \tag{2}
$$
计不同访问点数时可去掉 $z\Gamma_s\ge1$。两式分子均可在任意非负纵场内计算，因[逐路撤场](../arm/path.md#用多级场改变路径权)只增加测度。分母仍用全格零场值。$D_2=3/2$ 时 (1) 可用，但 $Y_s$ 缓变，尚未给出 (2)。

## 振幅读数与同侧比较

写 $U_i=\cos(2\theta_i)$，$F_v=\sum_i v_i U_i$。取光滑有界非负递增函数 $\psi$，在 $(-\infty,1]$ 上等于 $e^t$，在 $[2,\infty)$ 上为常数。对有限支撑 $v\ge0$ 和 $0<\lambda\le1$，写
$$
             H_v(x,y)=
        \langle\sin\theta_x\sin\theta_y\,\psi(\lambda F_v)\rangle .
$$
这只依赖有限点的物理读数，允许先在有限图计算再取自由极限。余图上的角记为 $\theta'_i$。按[有限桥的驻留恒等式](../../embedding/association/harmonic-bridge.md#保留两根普通腿)，把第一色换成第二色，有
$$
  H_v(x,y)=
       \int \mathbb E_p \psi\big(\lambda(W_v-D_v)\big)\,d\mu_{xy},
 \quad W_v=\sum_i v_i p_i^2\cos(2\theta'_i),\qquad
       D_v=\sum_i v_i T_i .                                      \tag{3}
$$
$\mathbb E_p$ 用边强 $\beta_\chi p_i p_j$ 的零场余图，因此 $W_v$ 关于零对称。

若一枚坐标或面对角反射 $\vartheta$ 保持 $v$，$x,y$ 在同一侧，则有
$$
                        H_v(x,y)\ge H_v(x,\vartheta y).           \tag{4}
$$
用[同侧折叠](reflection.md#反射时删去非对称场)的和、旋转差变量 $A=(s+s')/2$、$B=\mathcal R(s-s')/2$。在每对点上
$$
         U_i+U_{\vartheta i}=4[(A_i^1)^2+(B_i^2)^2]-2 .
$$
折叠后 $A_i=b_i n_i,B_i=\epsilon_i c_i n_i$，$\epsilon_i$ 是独立公平号。给定半径及各 $n_i$ 的每个分量的绝对值，$\psi$ 只给非负权。剩余符号在参考测度下独立公平，固定面点亦只需给定绝对值。展开镜像边对，$B_x^1 B_y^1$ 各项符号平均非负。乘二正是 (4) 的两边之差。先取关于该面对称的有限自由图，再取极限。这里无需 $\psi$ 的幂级数系数非负。

## 每级读数的权

取充分大固定整数 $L$，令 $s_j=r L^j$，$0\le j<k$，$k$ 最大使 $s_{k-1}\le s$。记
$$
    Q_j=Q_{s_j}(y),\qquad w_j=\frac{s_j^3 b_{s_j}^2}{Y_{s_j}},
         \qquad v_j=\frac{w_j}{\Gamma_{s_j}}\mathbf1_{Q_j},
         \qquad M=\sum_{j<k}w_j.
$$
由[真二荷正规变化](../pole/harmonic.md)及[二点平方在端点的累积](../integrated.md#三半端点的质量集中)，$w_j$ 一致有界，且对每个 $\epsilon>0$ 有 $w_m/w_j\le C_\epsilon L^{\epsilon|m-j|}$。事实上 $D_2<3/2$ 时 $Y_l\asymp l^3 b_l^2$，端点时 $Y_l$ 缓变。每对相邻尺度的 $Y$ 增量与较大尺度的 $l^3 b_l^2$ 可比，两值之比有界。故
$$
                  1+M\asymp1+\log(Y_s/Y_r).
$$

把全格零场 $F_v,F_u$ 的协方差记作
$$
           B(v,u)=\tfrac12\sum_{i,l}v_i u_l K(i-l).
$$
固定 $j$，取 $0\le v\le\sum_{m\ge j}v_m$，$u=\sum_{m\ge j}u_m$，其中 $0\le u_m\le v_m$，且 $|\operatorname{supp}u_m|\le C L^{j-m}|Q_m|$。则
$$
             B(v,v)\lesssim M,\qquad
             B(u,u)+B(u,v)\lesssim w_j.                          \tag{5}
$$
确实，$n\ge m$ 时由较大盒的行和，
$$
         B(v_m,v_n)\lesssim
             \frac{w_m w_n\,s_m^3 Y_{s_n}}{\Gamma_{s_m}\Gamma_{s_n}}
             = w_m b_{s_n}/b_{s_m}
             \lesssim\sqrt{w_m w_n}\,L^{-\nu(n-m)}
$$
对某个 $\nu>0$，用 $D_2>0$。又 $B(u_m,u_m)\lesssim L^{j-m}w_m$。故 $B(u_m,v_n)$ 除了两整盒的界外，按 Cauchy 还至多为 $C L^{(j-m)/2}\sqrt{w_mw_n}$，取两界的几何平均即可求和，因为 $w_m/w_j,w_n/w_j$ 只花任意小正幂。由 Ginibre，(5) 也是余图 $W$ 的协方差上界，所有 $p$ 同时适用。

## 逐次删角的费用

对上面的 $v,u$，在一条给定路上置 $A=\lambda(W_v-D_v)$。固定 $d\ge0$。有
$$
 \big|\mathbb E_p[\psi(A-\lambda d+\lambda W_u)
                        -\psi(A-\lambda d)]\big|
                                    \le C\lambda^2 w_j .           \tag{6}
$$
Taylor 二阶误差按 (5) 即可。一次项用 $\mathbb E_p W_u=0$，以及
$$
       \left|\operatorname{Cov}_p(\psi'(A-\lambda d),W_u)\right|
                \le\lambda\|\psi''\|_\infty
                                  \operatorname{Cov}_p(W_v,W_u).
$$
这里 $\lambda\|\psi''\|_\infty W_v\pm\psi'(A-\lambda d)$ 都随各点 $\cos(2\theta'_i)$ 递增，和 $W_u$ 用[振幅格条件](../amplitude/ward.md#一个逐窗估计)。这一步允许 $d$ 依赖于路。在 (6) 取 $d=D_u$，再由递增性与 (3) 得
$$
             H_{v+u}(x,a)\le H_v(x,a)+C\lambda^2 w_j G(x,a).      \tag{7}
$$

若 $u=w_j\mathbf1_C/\Gamma_{s_j}$，$C$ 是 $Q_j$ 内边长 $l_j=\lfloor s_j/200\rfloor$ 的整立方窗，$f_C$ 为均匀概率，则对 $0<z\le1$、$z\Gamma_{l_j}\ge1$ 有
$$
 \begin{split}
 H_{v+u}(x,f_C)
   &\le e^{-\tau_j}H_v(x,f_C)\\
   &\quad+C [\lambda^2 w_j+\tau_j(\lambda^2 M+z^{c_0})]G(x,f_C),
               \qquad \tau_j=c_1\lambda w_j z ,                    \tag{8}
 \end{split}
$$
其中 $c_0,c_1>0$，$c_1$ 可取充分小。先用 (6) 消去 $W_u$。对 $D_C\ge z\Gamma_{l_j}$ 的路有 $\lambda D_u\ge\tau_j$。此时 $A\le1$ 给 $\psi(A-\lambda D_u)\le e^{-\tau_j}\psi(A)$。其余情形由 $\psi$ 递增有界，仍可加上 $C\tau_j$ 得此上界。每条路上 $\Pr_p(A>1)\le C\lambda^2 M$，由 (5) 及 $D_v\ge0$。而 $D_C<z\Gamma_{l_j}$ 路径的总质量至多 $C z^{c_0}G(x,f_C)$，由[体窗下尾 (1)](../arm/lower.md#从体窗到正场的真实开路在二荷尺度有幂次下尾)，在有限盒用趋零场 $h=t\delta_x$，令 $t\downarrow0$ 后送盒增大。于是得到 (8)。

## 移动端点

只需处理 $M$ 充分大。略去最初的 $j_0=\lfloor M/(4\sup_j w_j)\rfloor$ 级，仍有 $\sum_{j\ge j_0}w_j\ge3M/4$，且 $s_{j_0}\ge L^{c M}$。置
$$
           \lambda=M^{-2/3},\qquad z=M^{-1/6}.
$$
$\Gamma_l$ 有正幂下界，故对所有保留的 $j$ 都有 $z\Gamma_{l_j}\ge1$。

按[逐级移动起点](root.md#每次向前移动一个小窗)的坐标及 $D_j$ 立方体，在这里把该立方体记为 $C_j$，$C_{j_0-1}=\{y\}$。每一步把 $a\in C_{j-1}$ 移到任意 $b\in C_j$，至多用三次反射，每次向 $x$ 同侧移动。令 $e_j=\sum_{i=j_0}^j\lceil s_i/4\rceil$，$e_{j_0-1}=0$，
$$
             V_j=\sum_{m\ge j,\ m<k}
                    v_m\mathbf1_{Q_{s_m-e_{j-1}}(y)} .
$$
在每次反射前将各项与其反射取最小，再按 (4) 移动。由这三次反射对 $y$ 的总位移不超过 $s_j/4$，最后可共同保留
$$
                 V_{j+1}+w_j\mathbf1_{C_j}/\Gamma_{s_j}.
$$
各次从第 $m$ 项丢失的部分都在厚度 $O(s_j)$ 的外壳，或 $m=j$ 时在整盒，符合 (5) 的支撑条件。故每次删角只须付 (7)。全部所用端点与 $x$ 的距离都和 $|x-y|_\infty$ 可比，因而加法误差中的 $G(x,a)$ 可用 $C G(x,y)$ 控制。

对所有 $b$ 作均匀平均后用 (8)，再对 $a$ 作均匀平均。记 $h_j=H_{V_j}(x,f_{C_{j-1}})/G(x,y)$，得到
$$
      h_j\le e^{-\tau_j}h_{j+1}
                  + C\tau_j(\lambda/z+\lambda^2 M+z^{c_0}) .
$$
$h_k$ 有一致上界，$\sum_{j\ge j_0}\tau_j\gtrsim M^{1/6}$。因 $\tau_j$ 有界，迭代后 $h_{j_0}\le C M^{-c}$。

在 $D_{Q_s(y)}\le\Gamma_r$ 上，
$$
           D_{V_{j_0}}\le \sum_{j\ge j_0}w_j\Gamma_r/\Gamma_{s_j}
                                     \le C
$$
由 $\Gamma$ 的幂次比较。按 (3)，$W_{V_{j_0}}\ge0$ 至少有一半条件概率，故每条这样的路在 $H_{V_{j_0}}(x,y)$ 的积分中至少留下固定正常数。送盒增大即得 (1)。

$D_2<3/2$ 时 $1+M\asymp1+\log(s/r)$。可取 $r=\min(s,\lceil C z^{1/3}s\rceil)$ 使 $\Gamma_r\ge z\Gamma_s$，因为 $b_r\gtrsim b_s$ 对 $r\le s$ 成立。若 $z\Gamma_s\ge1$，则 $z^{1/3}s\ge1$，故 (1) 给 (2)。最后，绝对时间逐点至多一，所以不同访问点数至少为总时间，且有起点。

本页还不能把硬端之间依路径挑出的首次穿越点直接当成 $y$。一段已曝光的路径可削弱余图，(4) 所需的反射对称未必保留。
