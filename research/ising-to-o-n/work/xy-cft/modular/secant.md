# 任意长度割线和删去的角带

**原格定理，研究推导待复核。** 对三维自由 XY 在 $\beta_\chi$ 的[直臂](sweep.md#直臂)，用[一排长平带](shelf.md)加强[正多边形估计](../action/polygon.md)。在任意长度的割线上先积遍全部相对臂长，再取角带上界。得到全前缀和有限时间窗口两种估计。后者在有限前缀的中间读数，不要求无穷将来的压强平均有界。

## 割线

取 $r=e^t$，采用 $X,Y,J_w$ 的原格记号。$0<\epsilon,v\le1$，令 $m_\epsilon$ 为取值在 $[0,1]$ 内的可测角权，满足 $1-m_\epsilon(\theta)\le\epsilon/\theta$。这包括[角输运](angle.md#真实格点读数)保留的权。置
$$
 \begin{aligned}
      F_v(t)&=E_r(vr)/v,\qquad
      Y_\epsilon(t)=\int_0^{\pi/2}m_\epsilon(\theta)J_\infty(r,\theta)\,d\theta ,\\
      L_{\epsilon,v}(t)
         &=\frac1v\int_0^v\int_0^{\pi/2}
                  (1-m_\epsilon(\theta))
                  [J_\infty(r,\theta)-J_w(r,\theta)]\,d\theta\,dw .
 \end{aligned}
$$
$F_v$ 是实际的有限长度割线，第一式下标 $v$ 不表示角带。由直臂积分及 $J_w\ge0$，
$$
 \boxed{\qquad 0\le [F_v(t)-Y_\epsilon(t)]_+
                         \le L_{\epsilon,v}(t)\le F_v(t)\le Y(t).\qquad} \tag{1}
$$
记 $\ell=\log 2$。用[实际压强](mean.md#共同的尺度代价)的 $\sigma\in(\gamma,1)$，则对所有 $k\ge1$，
$$
 \boxed{\qquad
    \int_0^{k\ell} L_{\epsilon,v}(t)\,dt
        \lesssim P_k \min\!\left(1,
                       (\epsilon/v^2)^{(1-\sigma)/(3-\sigma)}\right).
 \qquad}                                                            \tag{2}
$$

## 窗口

取[复返选取](selection.md#前缀和尺度)的 $Z\ge1$，将 $V$ 取大至支付[长平带 (2)](shelf.md#公共顶弧)需要的各项。对任意 $T>0$ 设
$$
               B_T(s)=1+\int_0^T(1+|t-s|)^{-2} Z(t)\,dt .
$$
给定 $\alpha>0$，$K_\alpha(s)=(\alpha/2)e^{-\alpha|s|}$。置
$$
    \lambda=\epsilon/v^2,\qquad
    D(\epsilon,v)=\min\{1,\lambda^{1/3}(1+|\log\epsilon|)^3\}.
$$
有只随 $\alpha$ 及固定模型改变的常数 $C_\alpha$，当
$\min(s,T-s)\ge C_\alpha(1+|\log\epsilon|)$ 时，
$$
 \boxed{\quad
    \int_0^T K_\alpha(t-s)L_{\epsilon,v}(t)\,dt
                   \lesssim_\alpha D(\epsilon,v) B_T(s).
       \quad}                                                       \tag{3}
$$
因而可取 $v=\epsilon^\rho$，$0<\rho<1/2$，误差保留正幂。特别地，只要 $s$ 离两端的距离趋于无穷且 $B_T(s)$ 有界，可以先送格距再缩角。与 (2) 不同，(3) 中的幂次不随压强的增长幂而变。

## 小角的积分

记
$$
        R_\eta(w,t)=\int_0^\eta[J_\infty(r,\theta)-J_w(r,\theta)]\,d\theta,
       \qquad A_\eta(v,t)=\frac1v\int_0^v R_\eta(w,t)\,dw .
$$
$\eta$ 超过 $\pi/2$ 时只取到 $\pi/2$。对 $n\ge10^7$，$\phi=\pi/(2n)$，$nw\ge10^3$，$\eta\le\phi/2$，有
$$
 \begin{aligned}
        R_\eta(w,t)&\le 2G_{n,w}(t)+2\eta W_{n,w}(t),\\
        G_{n,w}(t)&\lesssim
                 (nw)^{-1}\int_0^{\log(nw)} Z(t+z)\,dz
                         \qquad (t\ge0).
 \end{aligned}                                                       \tag{4}
$$

第一式是[公共弧的分拆 (10)](../action/polygon.md#扣下尖端)，用 $0<2(nw\xi-1)r\tan\phi<wr$。第二式只用该文[径向与横向比较 (4)–(7)](../action/polygon.md#横向延长的代价)，以 $-CY$ 作径向下界。两端 $q_-=nwr/16,\ q_+=nwr/12$ 都大于 $r$，$\log(q_+/r)\le\log(nw)$。单肩 $U_{4\phi}$ 已含在 $Z$ 内。所以这些式子只须此处的 $nw$ 下限，毋须再取 $n\ge w^{-8}$。

在全前缀上，(4) 中 $G$ 的积分至多为 $C(nw)^{\sigma-1}P_k$，用 $Z$ 的前缀界和 $P_{k+j}\lesssim 2^{\sigma j}P_k$ 即可。$W$ 的积分由[长平带 (2)](shelf.md#公共顶弧)至多为 $C n^2 P_k$。$w<10^3/n$ 的一段只用 $R_\eta\le Y$。故只要 $nv\ge10^3$，
$$
        \int_0^{k\ell} A_\eta(v,t)\,dt
             \lesssim P_k[(nv)^{\sigma-1}+\eta n^2].                 \tag{5}
$$
这里对 $w^{\sigma-1}$ 从零积分，常数可依赖 $\sigma>0$。记 $z=\eta/v^2$。当 $z$ 小于充分小的固定正数时，取
$$
            n=\left\lceil v^{-1} z^{-1/(3-\sigma)}\right\rceil .
$$
则 $nv$ 超过 $10^7$，$n\eta\le 2v z^{(2-\sigma)/(3-\sigma)}$，全部条件成立，(5) 的括号为 $O(z^{(1-\sigma)/(3-\sigma)})$。其余 $z$ 可用 $Y$。最后用
$$
    L_{\epsilon,v}\le A_\epsilon(v,\cdot)
              +\sum_{j\ge0}2^{-j} A_{2^{j+1}\epsilon}(v,\cdot)
                                                                    \tag{6}
$$
及 $(1-\sigma)/(3-\sigma)<1$ 求和，得到 (2)。

## 局部积分

给 $s$ 留出两端各至少 $C_0+3\log n$ 的距离。在 $[s,s+\ell]$ 对 $G_{n,w}$ 用 (4)。对每个 $Z(t+z)$ 的自变量，改变 $t\in[s,s+\ell]$ 时可出现的平移参数 $z$ 区间长不超过 $\ell$。故
$$
     \int_s^{s+\ell}G_{n,w}(t)\,dt
        \lesssim (nw)^{-1}(1+\log(nw))^2 B_T(s).
$$
对 $W_{n,w}$ 在[顶弧 (2)](shelf.md#公共顶弧)中再将起点从 $s-\ell$ 积至 $s+\ell$，得
$$
      \int_s^{s+\ell}W_{n,w}(t)\,dt
             \lesssim n^2(1+\log n)^2 B_T(s).
$$
确实全部平移距离至多 $C+2\log n$，且 $E\le Y$。仍先去掉 $w<10^3/n$，其余从 (4) 积分得
$$
   \int_s^{s+\ell} A_\eta(v,t)\,dt
     \lesssim B_T(s)\left[\frac{(1+\log(nv))^3}{nv}
                         +\eta n^2(1+\log n)^2\right].
$$
当 $z=\eta/v^2$ 足够小时改取 $n=\lceil v^{-1}z^{-1/3}\rceil$，则 $n\eta\le 2v z^{2/3}$，$\log n\lesssim 1+|\log\eta|$。于是对 $\epsilon\le\eta$，只用 $C(1+|\log\epsilon|)$ 的两端距离就有
$$
 \int_s^{s+\ell} A_\eta(v,t)\,dt
       \lesssim B_T(s)\min\!\left(1,
                         z^{1/3}(1+|\log\epsilon|)^3\right).
$$
对较大的 $z$ 仍用 $Y$。由 (6) 得到 (3) 的区间版本。

把距 $s$ 不超过 $C_\alpha(1+|\log\epsilon|)/2$ 的部分用长度 $\ell$ 的区间覆盖，每段使用
$B_T(s')\le (1+|s'-s|)^2B_T(s)$，以核的指数尾求和。外面的部分直接用 $L_{\epsilon,v}\le Y$ 和
$$
     \sup_{|z|\ge C_\alpha(1+|\log\epsilon|)/2}
                        K_\alpha(z)(1+|z|)^2\lesssim_\alpha\epsilon^{1/3}.
$$
取 $C_\alpha$ 充分大即得 (3)。

## 进入角输运

取任意 $s_i\to\infty$，$T_i-s_i\to\infty$，$\sup_i B_{T_i}(s_i)\le B<\infty$。如[有限时间选取](selection.md#真实磁场取列)中一样，可以使用 $N_i=e^{s_i}$ 上同一份非高斯复返磁场，并保留[磁方窗强实现](../action/unit.md#真时间与局域性)所需的前提。具体在选取时将本页所用的 $V$ 加入表中即可。下一式适用于任一有这些磁前提的根列。记 $q$ 为该极限的[磁读数](contact.md#两份磁代数)。对任意固定的 $a<\infty$，$|\xi|\le a$，有
$$
 \begin{aligned}
  \liminf_i\int_0^{T_i} K_\alpha(t-s_i-\xi)
                           Y_\epsilon(t)\,dt
       \ &\ge\ \int_{\mathbb R}K_\alpha(t-\xi)
                 \frac{q(e^t;v e^t)}v\,dt
                     -C_{\alpha,a}B D(\epsilon,v).
 \end{aligned}                                                      \tag{7}
$$
先由 (1)、(3) 去掉角损失，再用[有限矩阵试验 (3)](contact.md#可以积分的读数)即可。所有 $v>0$ 在格距极限前固定。由 $Y_\epsilon\le Y$，右侧的积分对 $0<v\le1$ 一致有界。令 $\epsilon\downarrow0$ 后，可在右边对全部固定 $v$ 的积分取上确界。保留的直臂量进入[角势导数 (2)](angle.md#真实格点读数)时正取正号。这里仍需把右边的磁读数同**同一列**的条带率比较，并未从 (7) 单独断定导数非负。
