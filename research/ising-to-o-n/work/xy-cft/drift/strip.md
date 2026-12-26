# 峰谱的边界窗与必须出现的奇异部分

**研究推导，待复核。** 三维最近邻临界自由 XY。沿 $R^{-\sigma}D_R\to0$ 的格距列，取[软墙峰谱](offset.md)或其[倾斜版](../axis/tilt.md)，$\sigma>0$ 缩小到[余图内行](../axis/interior.md)适用。假定规范二点极限**没有接触项**且质量谱满足
$$
             0<M=\int_{[0,\infty)}d\nu(m)<\infty .
$$
记 $\pi=\nu/M$，$\mathcal L f(m)=\int_0^\infty f(t)e^{-mt}\,dt$，$c_f=\int\mathcal Lf\,d\pi$。法距窗均非负、光滑、紧支于 $(0,\infty)$，切向径为 $L$。沿用 $Q_n$ 上的末态 $q$、$\lambda,V$ 及
$$
       A(f,g)=A_q(f,g)=\frac{\lambda}{2 X_R}
                     \sum_{x,y}\ell_f(x)U_0^q(x,y)\ell_g(y).
$$
以下用 $\operatorname{Lim}$ 表示依次取 $n\to\infty$、所给子列 $R\to\infty$、再 $L\to\infty$；对误差均取上极限，对固定常数的收敛指绝对误差的上述上极限为零。特别
$$
                  \operatorname{Lim}\mathbb E A(f,g)
                     = M \int \mathcal Lf\,\mathcal Lg\,d\pi .       \tag{1}
$$

## 结论

固定 $\psi\ge0$ 光滑紧支于 $(1,2)$，积分为一。取
$$
      r_i=4^{i-2k},\quad
      s_i(t)=r_i^{-1}\psi(t/r_i),\quad
      S_k=\sum_{i=1}^k\frac{2i-1}{k^2}s_i .
$$
则对任意固定 $f,g$ 有
$$
 \boxed{\begin{aligned}
   \lim_{k\to\infty}\operatorname{Lim}
           \mathbb E\,|A(f,S_k)-c_f A(S_k,S_k)|&=0,\\
   \lim_{k\to\infty}\operatorname{Lim}
           \mathbb E\,[c_fc_g A(S_k,S_k)-A(f,g)]_+&=0 .
 \end{aligned}}                                                     \tag{2}
$$
这里第二行没有换成绝对值。取 $f\not\equiv0$ 及任意常数 $b>c_f$，考虑事件
$$
                E_k=\{A(f,S_k)>b A(S_k,S_k)\}.
$$
当 $k\to\infty$ 取在最外层时，
$$
 \boxed{\begin{aligned}
  \mathbb E[\mathbf1_{E_k} A(S_k,S_k)]&\longrightarrow0,\\
  \mathbb E[\mathbf1_{E_k} A(f,f)]&\longrightarrow
                         M\operatorname{Var}_\pi(\mathcal Lf).
 \end{aligned}}                                                     \tag{3}
$$
若 $\nu$ 支撑不止一个点，第二个极限严格为正，与 $b$ 无关。因而只须在某个非零正窗上证明 $A(f,S_k)/A(S_k,S_k)$ 对按 $A(f,f)$ 偏置的环境依概率有界，即可推出单质量。分母在足够大的有限盒内几乎处处为正，因为有限速率的删除几乎必然保留所有正半径。

## 在一条实际臂以后加入另一种访问

先证一侧的下界
$$
   \lim_{k\to\infty}\operatorname{Lim}
                \mathbb E\,[c_h A(g,S_k)-A(g,h)]_+=0              \tag{4}
$$
对每个固定 $g,h$ 成立。下面所有下界都允许先乘任意 $0\le Y(q)\le1$，误差与选择无关。

沿 $\ell_g(x)$ 先读实际臂 $P:x\to0$。记
$$
   d\omega=\frac{\lambda}{X_R}Y(q)\ell_g(x)\,d\mathbb P(q)
                                                \,d\Pi^q_{x0}(P),
       \qquad a=q-T(P),\qquad B(u,v)=F^a_{uv}.
$$
对 $x$ 作计数求和。以实际时间在零点切开，得
$$
        \int B(0,\ell_h)d\omega=\mathbb E[Y A(g,h)] .
$$
在当前图的 $0\to y$ 上另作[双副本开迹](../../switch/background.md)，以 $I_u$ 记访问指示。把总质量取为 $B(0,y)$，访问读数取 $J_u=a_u I_u$。有
$$
  \begin{aligned}
        \int J_u &=B(0,u)B(u,y),\\
        \int J_u J_v &\le
       \left(\sqrt{B(0,u)B(u,v)B(v,y)}
                  +\sqrt{B(0,v)B(v,u)B(u,y)}\right)^2 .
  \end{aligned}                                                     \tag{5}
$$
第二式用[双访主项系数一](../../large-charge/tailorder.md#有限图上保留双访主项的系数一)的上界，$u=v$ 时也成立。两式只在当前辅助开迹上积分。

写 $t_u=-u_1/R$，取 $w_i(t)=s_i(t)/(M t)$。在 (5) 的测度上再积分 $\ell_h(y)$ 和 $\omega$，用 $\mathscr J$ 表总积分。置
$$
      N_i=X_R^{-1}\sum_u\ell_{w_i}(u)J_u,\qquad
      L_i=\mathbb E[Y A(g,s_i)] .
$$
对固定的 $k$，$n,R,L$ 趋于无穷后有
$$
 \begin{aligned}
   \mathscr J(N_i)
       &= (c_h+o_k(1)) L_i+o(1),\\
   \mathscr J(N_iN_j)
       &\le (c_h+o_k(1))L_i+C_{g,h}\,2^{i-j}+o(1)
                                    &&(i<j),\\
   \mathscr J(N_i^2)&\le C_{g,h}+o(1).
 \end{aligned}                                                     \tag{6}
$$
$o_k(1)\to0$ 一致于 $1\le i<j\le k$，而 $o(1)$ 表示先固定 $k$ 的 $\operatorname{Lim}$ 误差。若 $h=0$ 则直接成立。

## 平行于墙的整层极限

说明 (6)。半空间核为
$$
 G^H(u,v)=K(u-v)-K(u-\theta v),
      \qquad K(x)=\int\frac{e^{-m|x|_2}}{4\pi|x|_2}\,d\nu(m)
$$
其中 $\theta$ 反射法向坐标。在法距为 $t,s$ 的两层间，对第二点切向坐标积分得
$$
    D(t,s)=\int\frac{e^{-m|t-s|}-e^{-m(t+s)}}{2m}\,d\nu(m).
$$
零质量处按 $\min(t,s)$ 读。公式由每一质量的极坐标积分或直接取两项之差得到。特别
$$
      D(t,s)\le M\min(t,s),\qquad
      D h(t)=\int D(t,s)h(s)\,ds
                         =M t(c_h+o_k(1))\quad(0<t\le2 r_k).
                                                                    \tag{7}
$$
后一式用支配收敛，$h$ 支撑与零分开。

例如 (5) 第一式给
$$
    \mathscr J(N_i)
      =\int\sum_u B(0,u)\ell_{s_i}(u)\,
                       \frac{B(u,\ell_h)}{M t_u X_R}\,d\omega .
$$
由[单臂后的内区恢复](../axis/interior.md)，对固定 $i,k,L$，可在该积分中把 $B(u,\ell_h)/X_R$ 换成 $G^H$ 在第二端对此窗的连续积分，切向仍有截断。绝对误差趋零，因为 $1/t_u$ 此时有界，且可先去掉 $Y$。在 $|u'|\le LR/2$ 上，继续令 $L\to\infty$ 得 $Dh(t_u)$，收敛一致。事实上 $t_u$ 与第二端法距在固定紧集，切向半径 $l$ 充分大时，由 $G^H$ 的两项作差，尾核至多为 $C M(1+l)^{-3}$，对 $m$ 一致。其余 $u$ 的加权质量由
$$
       \mathbb E[A^{L}(g,s_i)-A^{L/2}(g,s_i)]
$$
控制，上标是两端的切向截断，故按 (1) 消失。由 (7) 即得 (6) 首行。

(5) 第二式中取从 $u$ 到 $v$ 的一项，分别用第 $i,j$ 个权，求和即是
$$
  \int\sum_u B(0,u)\ell_{s_i}(u)\frac1{M t_u X_R^2}
           \sum_v B(u,v)\ell_{w_j}(v) B(v,\ell_h)\,d\omega .
$$
固定 $i,j,k,L$，对两步用同一内区恢复的卷积式。这里用到没有接触项，才可把两次相近的位置一并按连续核计算。此处只需上界，因而可用非负性把两个内窗的切向截断都放开。落在第一端 $u$ 的系数至多为
$$
         \frac1{M t_u}\int D(t_u,s)\,w_j(s)\,Dh(s)\,ds
              \ \le\ (c_h+o_k(1))\int
                              \min(1,s/t_u)s_j(s)\,ds .
$$
$i\le j$ 时不超过 $c_h+o_k(1)$，$i>j$ 时多得 $2r_j/r_i$。由 (1) 和 $\mathcal Ls_i\le1$，各个 $L_i$ 在相应极限下统一有界。因此当 $i<j$，逆序项至多 $C4^{i-j}+o(1)$，两项的几何平均用 Cauchy 至多 $C2^{i-j}+o(1)$。同一层带只付有界常数。这就证明 (6)。

## 一侧界与等号

把 $N=\sum_i N_i$ 代入 $\mathscr J((1-N/k)^2)\ge0$。由 (6)，
$$
 \begin{aligned}
 \mathbb E[Y A(g,h)]
   &\ge \frac{2c_h}k\sum_i L_i
             -\frac{2c_h}{k^2}\sum_{i<j}L_i-o_k(1)-o(1)\\
   &\ge c_h\,\mathbb E[Y A(g,S_k)]-o_k(1)-o(1).
 \end{aligned}
$$
取 $Y$ 为两项之差为负的指示即得 (4)。

对固定 $k$，在 (4) 取 $g=S_k,h=f$，该式自身的层数另记为 $l$。依次取 $\operatorname{Lim}$、$l\to\infty$、$k\to\infty$，两边均值都趋于 $M c_f$，因为 $\mathcal L S_k\to1$ 有界收敛。用 $|x|=x+2[-x]_+$ 即得
$$
       \mathbb E\,|A(S_k,f)-c_f A(S_k,S_l)|\longrightarrow0 .
$$
同样先对固定 $k$ 取 $g=h=S_k$，得到
$$
       \mathbb E\,|A(S_k,S_k)-c_{S_k} A(S_k,S_l)|\longrightarrow0 .
$$
$c_{S_k}\to1$，两式合并可消去 $l$，证得 (2) 第一行。最后在 (4) 取固定 $g,h=f$ 并代入这一结论，得 (2) 第二行。

## 单图惯性隔出奇异部分

由 (2) 第一行，
$$
      (b-c_f)\mathbb E[\mathbf1_{E_k}A(S_k,S_k)]
               \le\mathbb E|A(f,S_k)-c_f A(S_k,S_k)|\longrightarrow0.
$$
在 $E_k^c$ 上，由[单图至多一个正特征值](offset.md#余下的一个环境比较)，
$$
     A(f,f)\le\frac{A(f,S_k)^2}{A(S_k,S_k)}
        \le c_f^2 A(S_k,S_k)
                    +(b+c_f)|A(f,S_k)-c_f A(S_k,S_k)|.
$$
结合 (2) 第二行，得 $A(f,f)$ 在 $E_k^c$ 上的积分趋于 $M c_f^2$。从 (1) 的总积分扣除即得 (3)。

本结论将端点的差异化为一项比值的紧性问题。单一格点图的正性只能保证各有限图上的比值有限，仍须在上述次序下一致控制其尾部。
