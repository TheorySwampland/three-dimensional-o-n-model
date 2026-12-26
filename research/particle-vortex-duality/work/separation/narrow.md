# 一荷底附近整条能带的单层高矩

**原格定理，研究推导待复核。** 三维最近邻零场自由 XY，$0<b<\beta_\chi$。取时间零整层的真律 $\pi$，$\mathcal H=L^2(\pi)$，$T$ 为一步平稳转移，$H=-\log T$ 以格距一计，$m=m_{\rm ax}(b)>0$。无柱界、热标或磁上指数条件。

对每个 $2<p<8$，存在 $\eta_p>0,\ m_p>0,\ C_p<\infty$，使 $0<m\le m_p$ 时
$$
      \boxed{\quad
         \|f\|_{L^p(\pi)}\le C_p\|f\|_2
          \qquad\left(f\in
         \mathbf1_{[m,(1+\eta_p)m]}(H)\mathcal H_1\right).
             \quad}                                                 \tag{1}
$$
$\mathcal H_1$ 为荷一子空间。允许任意动量、任意叠加及无穷层。相同估计适用荷负一。只用中性去真空的谱下界 $2m$ 时，(1) 可证至 $p<4+2\sqrt2$。额外动用四荷下界 $4m$ 给出八以内的全部指数。

由对偶性，令 $\Pi$ 表上述带投影，则
$$
      \|\Pi F\|_2\le C_p\|F\|_{p/(p-1)},\qquad
      \|\Pi \mathbf1_B\|_{2\to2}\le C_p\pi(B)^{1/2-1/p} .            \tag{2}
$$
第二式的 $\mathbf1_B$ 是任意事件的乘法算子。这使稀有事件上的局部荷一读数即使有二阶范数，仍不能单独承载低能谱。应用见[原格层原子的局部向量](bounded.md)。

## 能量和两种非线性测试

按[整层 Markov 性](../../../ising-to-o-n/work/ising-ii/plane.md#整层-markov-性)，$T$ 是自伴 Markov 正收缩，正时间反射空间使用此转移。由[中性去真空隙 (2)](../mass/threshold.md#谱的下限)及[原格荷配对](../mass/limit.md#不借用粒子极点的谱底)，在荷零去真空和荷四空间有
$$
    1-T\ \ge\ \lambda_2,\ \lambda_4\quad\text{分别成立},
              \qquad \lambda_j=1-e^{-jm}.
$$
定义 $\mathscr E(u,v)=\Re\langle u,(1-T)v\rangle$。它就是相邻两层上 $(u_1-u_0)\overline{(v_1-v_0)}$ 的实部均值除二。

设 $k=p/2$，$1<k<4$，取任意 $K\ge1$。对 $r\ge0$ 记
$$
 \begin{gathered}
           g(r)=r\min(r,K)^{k-1},\qquad
           d(r)=r\min(r,K)^{2k-2},\qquad r\,d(r)=g(r)^2,\\
           a_k=(2k-1)/k^2 .
 \end{gathered}
$$
对 $z=r e^{\mathrm i\theta}$ 记
$$
         F(z)=e^{\mathrm i\theta}d(r),\qquad
                  U(z)=e^{4\mathrm i\theta}g(r) .
$$
在零点都取零。对任意 $z,w$，
$$
 \begin{aligned}
  \Re[(\bar z-\bar w)(F(z)-F(w))]
       \ &\ge\ (a_k-1/16)(g(|z|)-g(|w|))^2
                                      +\tfrac1{16}|U(z)-U(w)|^2 .   \tag{3}
 \end{aligned}
$$
写 $t=|w|$，$\phi$ 为两相位之差。左边为
$$
          (r-t)(d(r)-d(t))+(r d(t)+t d(r))(1-\cos\phi).
$$
第一项至少为 $a_k(g(r)-g(t))^2$，在两半区直接有 $d'\ge a_k (g')^2$，积分后用 Cauchy。第二项至少为 $2g(r)g(t)(1-\cos4\phi)/16$，由算术几何均值及 $|\sin 2\phi|\le4|\sin(\phi/2)|$。合并即得 (3)。

对荷一 $f$，$g(|f|)$ 中性，$U(f)$ 按荷四转动，二者模相同。于是
$$
     \mathscr E(f,F(f))
       \ge ((a_k-1/16)\lambda_2+\lambda_4/16) E_\pi g(|f|)^2
                   -(a_k-1/16)\lambda_2(E_\pi g(|f|))^2 .           \tag{4}
$$
第一项系数除以 $\lambda_1$，当 $m\to0$ 趋于 $2a_k+1/8>1$。这里严格性恰用 $k<4$。若在 (3) 仅保留径向第一项，系数极限为 $2a_k$，在 $1<k<2+\sqrt2$ 时仍严格大于一。

## 对整条能带吸收误差

令 $\mathcal V=\mathbf1_{[m,(1+\eta)m]}(H)\mathcal H_1$。对 $\|f\|_2=1,\ f\in\mathcal V$，
$$
              (1-T)f=\lambda_1 f+\eta\lambda_1 h,\qquad
                          h\in\mathcal V,\quad\|h\|_2\le1 .
$$
因 $x\mapsto1-e^{-x}$ 凹，余项仍在**相同能带**，并有上式范数。取
$$
         M_K=\sup_{v\in\mathcal V,\ \|v\|_2\le1}
                            E_\pi g(|v|)^2\le K^{2k-2}.
$$
利用 $d$ 递增，有 $u d(r)\le g(r)^2+g(u)^2$，只须按 $u\le r$ 或 $u>r$ 分开。故
$$
          \mathscr E(f,F(f))
                 \le \lambda_1 E_\pi g(|f|)^2 +2\eta\lambda_1 M_K .
$$
固定 $m_p$ 足够小，使 (4) 第一项系数至少为 $(1+\delta_p)\lambda_1$，取 $\eta<\delta_p/4$。于是
$$
                  M_K\le C_p
                            \sup_{\|f\|_2\le1,\ f\in\mathcal V}
                                      (E_\pi |f|^k)^2 .
$$
在 $k\le2$ 时右端至多 $C_p$，令 $K\to\infty$ 得 (1)，特别是 $p=4$。在 $2<k<4$ 时先收窄到同时允许 $p=4$ 的带和质量范围，右边仍有统一上界。再送 $K$ 即得全部 (1)。这一步没有假定带投影的核存在或有正系数。
