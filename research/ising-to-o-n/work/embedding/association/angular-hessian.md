# 投影后验的角导数与振幅混合二阶导数

采用[强投影的角变差](angular-cost.md)的有限盒和坐标。固定同一份自旋，令
$$
 X_j=v_\theta\cdot s_j,\qquad Y_j=w_\theta\cdot s_j,\qquad
 t_j=X_j^2,\qquad X_j'=-Y_j,\quad Y_j'=X_j .
$$
$\mathbb E$ 表示该盒全对齐自旋律的期望，$m_n=\mathbb E(s_o\cdot e_1)$。记
$$
 a=a(\theta,t)=\mathbb E[X_o\mid t],\qquad
 f_j=\mathbb E[X_j\mid t],\qquad g_j=\mathbb E[Y_j\mid t].
$$
以下 $0<\theta<\pi/2$。上点 $\dot a$ 表示保持自旋不动时的**全导数**，下标 $a_j=\partial_{t_j}a,a_{jk}=\partial_{t_jt_k}a$ 只微分振幅平方。$a_\theta$ 是固定 $t$ 时的偏导。设
$$
 P_{jk}=\mathbb E[X_jX_k\mid t],\qquad
 Q_{jk}=\mathbb E[Y_jY_k\mid t],\qquad
 D_{jk}=\operatorname{Cov}(X_o,X_jX_k\mid t).
$$
这些量和 $a_j$ 都非负，由给定振幅后两色独立、各自外场非负及 Griffiths 得到。特别有 $D_{jj}=0$，而且
$$
                   0\le D_{jk}\le 2(r_o-a).
$$
事实上 $|X_j X_k|\le1$，用 $X_o-r_o$ 和中心化的 $X_j X_k$ 求乘积即可。

## 一般测试公式

令 $w\in C_c^2((0,\pi/2))$，$B=B(\theta,t)$ 为任意二次连续可微函数。仅假定在 $w$ 的支撑上
$$
                  |B|+|B_\theta|\le L.
$$
这个条件不涉及对振幅的任何导数。则
$$
 \boxed{\qquad
  \int w\,\mathbb E[\dot a\dot B]\,d\theta
      =4\int w\,\mathbb E\sum_{j\ne k}B_{jk}D_{jk}Q_{jk}\,d\theta
                         + O_w(L m_n).
 \qquad}                                                           \tag{1}
$$
误差常数与整个盒子、测试的振幅导数无关。

有限盒中 $a$ 关于 $t$ 的光滑性包括端点，因为配分和 $X_o$ 分子都是关于每个 $r_j=\sqrt{t_j}$ 的偶整函数。由符号正场比较，
$$
   a_\theta\le0,\qquad
   \mathbb E[\dot a\mid t]
       =a_\theta-2\sum_j a_j f_jg_j\le0,\qquad
   \mathbb E\dot a=-m_n\sin\theta .
$$
又 $\mathbb E a=m_n\cos\theta$，$\mathbb E g_o=m_n\sin\theta$。因此 $\mathbb E[\dot a B],\mathbb E[Y_o B],\mathbb E[X_o B]$ 的绝对值均至多为 $L m_n$，即使 $B$ 可以变号也成立。

对正交式 $\mathbb E[(X_o-a)B]=0$ 微分两次，乘 $w$ 积分，在 $\ddot a$ 项作一次分部积分，并将 $Y_o\dot B$ 的角导数转移至 $wY_o$ 上，得
$$
 \int w\mathbb E[\dot a\dot B]\,d\theta=
  \int w\mathbb E[X_o B+(X_o-a)\ddot B]\,d\theta
       +\int w'\mathbb E[(2Y_o+\dot a)B]\,d\theta .
$$
$\ddot B$ 中的 $B_{\theta\theta}$ 以及 $\sum_j B_j\ddot t_j$ 都只读 $t$，因为 $\ddot t_j=2(1-2t_j)$。对 $\mathbb E[(X_o-a)B_\theta]=0$ 再微分一次，剩下的混合项满足
$$
      \mathbb E[(X_o-a)\sum_j B_{\theta j}\dot t_j]
                 =\mathbb E[(Y_o+\dot a)B_\theta]=O(Lm_n).
$$
最后 $\dot t_j=-2X_jY_j$，所以条件于 $t$ 后
$\mathbb E[(X_o-a)\dot t_j\dot t_k\mid t]=4D_{jk}Q_{jk}$。这就证明 (1)。

## 可选后验函数本身

在 $w$ 的支撑上有
$$
                       0\le -a_\theta\le (\tan\theta)a .
$$
确实所有第一色外场同时乘 $\cos\theta$，磁化沿非负场射线由 GHS 为凹函数，从零开始，故切线斜率至多为割线斜率。于是可取 $B=a$，得到
$$
 \boxed{\quad
    \int w\mathbb E[(\dot a)^2]\,d\theta=
       4\int w\mathbb E\sum_{j\ne k}a_{jk}D_{jk}Q_{jk}\,d\theta
                                 +O_w(m_n).
 \quad}                                                            \tag{2}
$$
若沿某列 $\mathbb E[a(0,t^0)^2]\ge c m_n$，则在[角变差定理](angular-cost.md#任意小角区间中的发散)给出的开区间中任取不恒零的 $w\ge0$，(2) 右侧的带符号和除以 $m_n$ 必趋于正无穷。事实上取 $w$ 有正下界的非退化闭区间，强磁化区内正变差已有此结论，而该区的联合质量为 $O(m_n)$，用 Cauchy–Schwarz 即得平方导数版本。

更一般地，对任意固定的 $C^2$ 函数 $\psi:[0,1]\to\mathbb R$，可取 $B=\psi(a)$。写
$$
 V=\sum_{jk}a_j a_k P_{jk}Q_{jk},\quad
 U=\sum_{jk}a_j a_k D_{jk}Q_{jk},\quad
 S=\sum_{jk}a_{jk}D_{jk}Q_{jk}.
$$
则
$$
 \boxed{\qquad
     \int w\,\mathbb E[\psi'(a)(V-S)-\psi''(a)U]\,d\theta
                   = O_w((\|\psi\|_\infty+\|\psi'\|_\infty)m_n).
 \qquad}                                                           \tag{3}
$$
这是因为 $\mathbb E[(\dot a)^2\mid t]-4V=a_\theta^2-4a_\theta\sum a_j f_jg_j$ 非负，由上面的显式角导数界和有符号漂移的均值可知其期望为 $O_w(m_n)$。公式 (3) 中的误差仍不依赖 $\psi''$ 的大小。

## 无混合正部时的梯度比较

当 $B$ 只依赖 $t$、逐坐标递增且 $B_{jk}\le0$ 于 $j\ne k$ 时，由 (1) 立即有
$$
      0\le\int w\,\mathbb E\sum_{jk} a_j B_k P_{jk}Q_{jk}\,d\theta
                                 \le C_w\|B\|_\infty m_n
                        \qquad(w\ge0).
$$
直接展开 $\dot a\dot B$，除所写项的四倍外，剩余条件均值为 $-2a_\theta\sum B_k f_k g_k\ge0$。特别地可用 $B=1-\exp(-\sum c_k t_k)$，$c_k\ge0$，常数不随权重和支撑变化。对磁化本身，混合导数没有以上符号保证。(2) 只排除了以对角二阶导数解释发散的可能，未直接控制 $S$。

## 按后验水平分解

对于 $w\ge0$，按 $a$ 推前，置
$$
   \lambda(ds)=\int w\,\mathbb E[(V-S)\,\delta_a(ds)]\,d\theta,
   \qquad
   \gamma(ds)=\int w\,\mathbb E[U\,\delta_a(ds)]\,d\theta.
$$
逐环境有 $0\le U\le (r_o-a)V$。确实 $U$ 是 $X_o$ 和 $(\sum a_jX_jY_j)^2$ 的条件协方差，后一个量非负，其条件期望为 $V$。下界来自逐项正性。更一般地，写 $\circ$ 表示矩阵逐项积，有
$$
      -(r_o+a)P\circ Q\preceq D\circ Q\preceq(r_o-a)P\circ Q ,
$$
由同一平方测试换任意实系数得到。

在 (3) 中取 $\psi(x)=\int_0^x h(z)\,dz$，可知存在全变差至多 $C_w m_n$ 的有号测度 $\epsilon$，使得对每个光滑实函数 $h$，
$$
                 \lambda(h)-\gamma(h')=\epsilon(h).
$$
因为左侧只受 $h$ 在 $[0,1]$ 上的上确界控制。将测度延拓为实线上的有限测度，上式说明 $\gamma$ 有一个有界变差密度
$$
         {d\gamma\over ds}(s)
            =(\lambda-\epsilon)((s,\infty))\qquad\text{几乎处处}.
$$
事实上右侧作为分布的导数为 $\epsilon-\lambda$，与 $\gamma$ 相同，且两者在 $s>1$ 都为零。因此
$$
 \int w\,\mathbb E[\mathbf1_{\{a>s\}} S]\,d\theta
      \le \int w\,\mathbb E[\mathbf1_{\{a>s\}} V]\,d\theta+C_w m_n
$$
对所有 $s\in[0,1]$ 成立，先取几乎处处的水平，再由右连续性补足。取下尾时方向相反。此处控制的是两个量的差和水平导数，还未得到其中任一量的统一上界。
