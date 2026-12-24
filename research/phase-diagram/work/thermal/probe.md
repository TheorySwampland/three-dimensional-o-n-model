# 用较大的条件圆周场读取磁化

三维最近邻单位球面，$N\ge3$，$\beta$ 在任意正紧区间 $J$。本页用[共端谐波比](terminal.md)和[平方半径输运](radius.md#一次输运)，不必在两场间比较每一步的角关联。研究推导，待复核。

## 结论

令

$$
       \gamma_N=
       \begin{cases}
             1/5220, & N=3,4,\\
             1/8510, & N\ge5.
       \end{cases}
$$

对 $0<h\le1$，有

$$
  \boxed{\begin{aligned}
      0\le M_\beta(h)-m_\beta&\le C h^{\gamma_N},\\
          |m_{\beta'}-m_\beta|&\le C|\beta'-\beta|^{6\gamma_N/(5+6\gamma_N)}.
  \end{aligned}}                                                       \tag{1}
$$

这里 $C$ 只依赖 $N,J$。允许两端都在有序相，也允许有任意多次相界穿越。在零磁化点有[更大的指数](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md#结论)。

## 加一份二次球谐

写 $a_\beta=\nu_{\beta,0}(X_0^2-Z_0^2)$，$Z$ 为一根横向坐标，$\nu_{\beta,0}$ 沿 $X$ 轴撤场。记 $p(s,v)$ 为指数中有 $s\sum X_i+v\sum(X_i^2-Z_i^2)$ 的每点压强，略去固定的 $\beta$。则对充分小的 $v>0$，

$$
               p(0,v)\le p(0,0)+v a_\beta+C v^{1+1/45}.             \tag{2}
$$

事实上将 $X_i^2-Z_i^2$ 写为常数一减去横向各轴平方，$Z$ 轴扣两次。共 $N$ 个负平方，用 Hölder 分到 $N$ 份相同指数，各份只压低一根横轴，系数是 $-Nv$。这些压强由对称性相等，再用[单轴压强 (1)](axis.md#结论)并合并一次项即可。

## 只改变角场

在偶周期图体积 $V=L^3$ 上，令 $r_i=\sqrt{X_i^2+Z_i^2}$，以 $\lambda_s$ 表示没有二次球谐时场 $s$ 的半径表律。记 $P(r;s,v)$ 为给定这张表后的每点圆周角压强，边强 $\beta r_i r_j$，一次场 $s r_i$，二次项 $v r_i^2\cos(2\theta_i)$。记

$$
      g_i(s,r)=r_i\langle\cos\theta_i\rangle_{s,r},\qquad
      b_i(s,r)=r_i^2\langle\cos(2\theta_i)\rangle_{s,r},
$$

均在 $v=0$ 读取。因 $\partial_s P(r;s,0)=V^{-1}\sum_i g_i(s,r)$，$\partial_v P(r;s,0)=V^{-1}\sum_i b_i(s,r)$，由[共端角比 (2)](terminal.md#结论)，对 $0<l<t$，

$$
     0\le[g_i(t,r)-g_i(l,r)]^4\le b_i(t,r)-b_i(l,r).
$$

这里使用 $r_i^4\le r_i^2$，而 $g_i$ 非降。以下对 $\lambda_l$ 积分时先让 $L\to\infty$，再令 $l\downarrow0$。凸性及 Jensen 不等式给出

$$
 \begin{aligned}
    v\mathbb E_{\lambda_l} b_0(t,r)
        &\le\mathbb E_{\lambda_l}
                  [P(r;t,v)-P(r;t,0)]\\
        &\le\mathbb E_{\lambda_l}
                  [P(r;t,v)-P(r;l,0)]\\
        &\le p_L(t,v)-p_L(l,0)\le p_L(0,v)+t-p_L(l,0).
 \end{aligned}
$$

第二步使用一次场非负时角压强不减。第三步先对固定半径作指数矩，再去条件，全图其余坐标的条件因子不受场项改变。送极限时 $\mathbb E_{\lambda_l}b_0(l,r)\to a_\beta$。因此由 (2)，取 $v=t^{45/46}$ 得

$$
    \limsup_{l\downarrow0}\limsup_{L\to\infty}
          \mathbb E_{\lambda_l}[g_0(t,r)-g_0(l,r)]
                                     \le C t^{1/184}.               \tag{3}
$$

若 $N=3,4$，由[半径的场单调](frequency.md#三维模型的实际撤场)，直接有 $\mathbb E_{\lambda_l}b_0(t,r)\le\mathbb E_{\lambda_t} b_0(t,r)$，因为该读数对整张半径表非降。用[横向平方和 (1)](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md#结论)，(3) 右侧此时可改为 $C t^{1/144}$。

## 桥接真实半径表

取 $0<l<h<t/2$，令 $\Phi(r)=P(r;t,0)-P(r;h,0)$。由[角压强的半径导数 (4)](radius.md#第三张角图的能量)，

$$
       |\Phi(r)-\Phi(r')|\le C V^{-1}\sum_i |r_i^2-(r'_i)^2|.
$$

由[整表一次输运 (2)](radius.md#一次输运)，$\lambda_h$ 与 $\lambda_l$ 下 $\Phi$ 的均值之差的绝对值在两重极限中至多 $C h^{1/46}$。$N=3,4$ 时因半径单调耦合，只须用 $\mathbb E_{\lambda_h}r_0^2-\mathbb E_{\lambda_l}r_0^2$，由同一[横向平方和](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/bubble.md#结论)可改为 $C h^{1/36}$。

一端的角压强割线下界给真实磁化，另一端的上界只用固定半径提高后的场。确切地说，

$$
       M_{\beta,L}(h)\le\frac{\mathbb E_{\lambda_h}\Phi}{t-h},
              \qquad
       \frac{\mathbb E_{\lambda_l}\Phi}{t-h}
                  \le \mathbb E_{\lambda_l} g_0(t,r).
$$

写 $d=36$ 当 $N=3,4$，其余 $d=46$。取极限后用 (3) 及 $\mathbb E_{\lambda_l}g_0(l,r)=M_{\beta,L}(l)$ 得

$$
                M_\beta(h)-m_\beta
                    \le C(t^{1/(4d)}+h^{1/d}/t).
$$

取 $t=h^{4/(4d+1)}$，小场时 $t>2h$，得指数 $1/[d(4d+1)]$，其余场用有界性。最后由[真实场的变温上界](../../../ising-to-o-n/work/uniform-phase-diagram/arm/thermal.md#结论)及 $M\le1$，在两温度共同取 $h=|\beta'-\beta|^{6/(5+6\gamma_N)}$ 得 (1) 的第二式。该论证仍未给出温度方向的符号。
