# 可和侧的磁化率和指数衰减率

研究推导，待复核。用[临界平移](shift.md)的 $G_0,\sigma,b_N=NG_0-\sigma,J$，在 $N$ 充分大时考虑
$$
            |\beta-NG_0|\le C_0,\qquad m_*(\beta)=0 .
$$
$C_0$ 固定。记 $U_t=(\mathcal L+t)^{-1}$，$\mathcal L$ 为正格点 Laplace 算子，$g$ 为零场偶周期极限的点积二点。

## 结论

令 $d=b_N-\beta,\ d_+=\max(d,0)$。在上述整个窗口上有
$$
 \boxed{\quad
    \sup_x |\beta g(x)-N U_{(4\pi d_+/N)^2}(x)+J(x)|
                                \le C N^{-1/600}.
 \quad}                                                               \tag{1}
$$
若另有 $d\ge d_0>0$，则
$$
 \boxed{\begin{aligned}
      \frac1{N^2}\sum_x g(x)&=
           \frac1{G_0(4\pi d)^2}+O(N^{-1/600}),\\
      N\lim_{n\to\infty}\frac{-\log g(ne_1)}n
                   &=4\pi d+O(N^{-1/600}).
 \end{aligned}}                                                        \tag{2}
$$
这里是无限格点的磁化率。误差常数可依赖 $d_0,C_0$。由[阈值估计](shift.md#结论)，对 $d\ge d_0$ 可事先去掉 $m_*=0$ 假设。对 $|d|$ 很小的情形另给出不区分是否可和的界。

## 质量由温差给出

取[无发散假设的远端方程 (1)–(2)](smooth.md#结论)的 $\mu,\epsilon_N,\gamma$，令
$$
      t=(\mu+2\epsilon_N)/\beta,\qquad
      \epsilon_N/\beta\le t\le C L^{30}N^{-2},\qquad L=\log(2N).
$$
先证明
$$
     \sup_x|\beta g(x)-N U_t(x)+J(x)|
                 \le C L^{35}N^{-1/480}.                            \tag{3}
$$
确实[局部主项 (4)–(5)](shift.md#全格上的局部主项)只用到了 $\delta$ 有界、$\|g-G\|_\infty$ 和 $|2-\delta-D^*_0|$ 的初始界。这些由[短程的常数 (3)–(5)](smooth.md#短程的常数)给出。因而对
$$
     e=\beta(\mathcal L+t)g-N\mathbf1_0-F
$$
仍有 $\|e\|_\infty\le C L^{30}N^{-1/2}$。这里 $F$ 正是[两个格点核](shift.md#两个格点核)的 $\widehat F=-hM$。按[临界平移的逆 Laplace 估计](shift.md#逆-laplace-与两端误差)，$R=N^{1/10}$，内盒花费 $C R^2L^{30}/\sqrt N$，外面的 $F$ 及带 $\langle x\rangle^{-2}$ 的部分花费 $C L^{70}/R$，只剩下
$$
         C\epsilon_N\|U_t*g\|_\infty+C N^{-18}/t
               \le C'\epsilon_N/\sqrt t+C N^{-18}/t .
$$
这里与前述估计的差别是没有零频原子，也无需把 $U_t$ 换成 $U_0$。$\epsilon_N/\sqrt t\le\sqrt{\beta\epsilon_N}\le C L^{35} N^{-1/480}$。再用 $\|U_t*F+J\|_\infty\le C\sqrt t\log(2/t)$，得到 (3)。

在原点有
$$
        U_0(0)-U_t(0)=\frac{\sqrt t}{4\pi}+O(t).
$$
这是积分 $t/(\lambda(\lambda+t))$。在原点小球内把 $\lambda$ 换成 $|p|^2$，由 $\lambda-|p|^2=O(|p|^4)$ 误差密度至多 $C t/|p|^2$，其余延拓到全空间只花费 $O(t)$，径向积分给出常数。代入 (3) 并用 $g(0)=1$、$J(0)=\sigma$，得到
$$
             N\sqrt t=4\pi d+O(L^{35}N^{-1/480}).                   \tag{4}
$$
特别 $d\ge-C L^{35}N^{-1/480}$。用格林核的保序性和 Fourier 积分，
$\|U_t-U_s\|_\infty=|U_t(0)-U_s(0)|$，将 (4) 代回 (3)，即得 (1)。

## 远区乘性比较

置 $s_\pm=(\mu\pm\epsilon_N)/\beta$，$\eta_N=C N^{-1/200}$。对每个 $|x|_\infty\ge H_0=N^{51/100}$，
$$
     g(x)\ \ge\ (1-\eta_N)\frac N\beta U_{s_+}(x),
                                                                         \tag{5}
$$
且若 $\mu>\epsilon_N$ 则
$$
     g(x)\ \le\ (1+\eta_N)\frac N\beta U_{s_-}(x).                     \tag{6}
$$
不要求 $s_+>0$。事实上在 $H_0-2\le|x|_\infty\le H_0+1$，由
$\|g-G\|_\infty\le C/N$，
$U_s(x)=U_0(x)+O(\sqrt s)$ 及 $U_0(x)\asymp H_0^{-1}$，两项相对误差均至多 $C H_0 L^{15}/N$。又有 $|\gamma/g-1|\le C N^{-1/200}$。因此只须将 $\gamma$ 在该处与两端比较，再在 $\gamma$ 的外区分别用
$$
             (\mathcal L+s_+)\gamma\ge0,\qquad
             (\mathcal L+s_-)\gamma\le0 .
$$
前式与 $U_{s_+}$ 比较，下限在无穷远自动成立。使用后式时 $s_->0$ 且 $\gamma$ 趋零，因为 $\widehat g$ 为可积密度。最大值原理给出全外区的比较。最后再用一次 $\gamma/g$ 的相对误差，得到 (5)–(6)。

## 阈值两侧

当 $d\ge d_0$ 时，(4) 保证 $\mu>\epsilon_N$，且
$$
              N\sqrt{s_\pm}=4\pi d+O(L^{35}N^{-1/480}).
$$
在 (5)–(6) 求和，内盒 $g$ 及 $U_{s_\pm}$ 的和均为 $O(H_0^2)$，又 $\sum U_s=1/s$ 对 $s>0$ 成立。因 $N/\beta=1/G_0+O(1/N)$，这给出 (2) 第一式。

柱轴上的 $g(ne_1)$ 正且对数凸，由整数面和半整数面反射正性即得，所以指数率存在。对任意 $s\ge0$，格林核相应的轴向指数率是
$\operatorname{arcosh}(1+s/2)$。确实先固定两个横动量并记
$$
        \alpha(p_2,p_3)=\operatorname{arcosh}
                   (1+s/2+2-\cos p_2-\cos p_3).
$$
一维格林核为 $e^{-\alpha n}/(2\sinh\alpha)$，可直接代差分方程验证。其横动量积分的指数率为 $\alpha$ 的最小值，$s=0$ 时权仍可积。由 (5)–(6) 夹逼及 $\operatorname{arcosh}(1+s/2)=\sqrt s+O(s^{3/2})$，得到 (2) 末式。

不取固定下界 $d_0$ 时，(4)–(5) 仍给出
$$
 \boxed{\quad
      \sum_x g(x)\ge \frac{c N^2}{(d_++L^{35}N^{-1/480})^2},
       \qquad
      \lim_n\frac{-\log g(ne_1)}n
                 \le\frac C N(d_++L^{35}N^{-1/480}).
 \quad}                                                              \tag{7}
$$
若 $g$ 不可和，则 (6) 强迫 $\mu\le\epsilon_N$，由 (4) 就有 $|d|\le C L^{35}N^{-1/480}$。将[共同平移](shift.md)先用于 $\beta_*$ 及所有有序边界，使之落入固定的 $C_0$ 窗口，再用本页，得到
$$
     |\beta_*-b_N|+
       \sup_{\lambda\in\partial\{m_*>0\}}|\lambda-b_N|
                  \le C L^{35} N^{-1/480}.
$$
因此对所有 $\beta\ge\beta_*$ 而 $m_*(\beta)=0$ 的点，自动有 $|\beta-b_N|\le C L^{35}N^{-1/480}$。这里用到充分高逆温必有序和有序集开。即使这一区域存在可和点，它们的无限格点磁化率也都至少为 $c N^{2+1/240}L^{-70}$。尚未证明这类点不存在。
