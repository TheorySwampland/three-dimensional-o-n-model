# 把同号四点差的每对按行和排序

**研究推导，待复核。** 用[任意固定荷的定向估计](orient.md)的有限图、$N\ge3$、$z=X+\mathrm iY$ 及非负窗 $w$。以下把两枚同号腿留作自由指标，不用位置差分、向外正则性、格距下界或反射。弱行和强行之间的项一律放到较强的行。

## 有限图

写 $G(i,j)=\langle z_i\bar z_j\rangle$，取 $G(w,w)=1$。只看 $w_i>0$ 的位置。令
$$
 \begin{gathered}
   h_i=G(i,w),\qquad \mu_i=w_i h_i,\qquad
   k_{ij}=\frac{G(i,j)}{h_i h_j},\\
   s_{ij}=1-\frac{\langle z_i z_j\bar z_w^2\rangle}{2 h_i h_j},
       \qquad m_i=\sum_j\mu_j s_{ij},\qquad
   \Delta=1-\langle |z_w|^4\rangle/2 .
 \end{gathered}
$$
总质量 $\sum\mu_i=1$，无响应点直接去掉。假设 $0\le\gamma<1,\ C_0\ge1$ 且
$$
         \sum_j \mu_j k_{ij} p_j\le C_0
                     \left(\sum_j\mu_j p_j\right)^{1-\gamma}
                  \qquad\text{所有 }i,\quad 0\le p_j\le1 .           \tag{1}
$$
例如 $k$ 各行在 $L^q(\mu)$ 一致有界，$q>1$ 时可取 $\gamma=1/q$。则有
$$
  \boxed{\begin{aligned}
    \sum_{j:m_j\le m_i}\mu_j s_{ij}^2
         &\le C C_0^{1/6} m_i^{\,1+(1-\gamma)/6},\\
    \sum_{ij}\mu_i\mu_j s_{ij}^2
         &\le C C_0^{1/6}\Delta^{\,1+(1-\gamma)/12}.
  \end{aligned}}                                                    \tag{2}
$$

## 只在较弱的一侧配窗

由[同号二腿型](../spur/barrier.md#有限图的不等式)，$s\succeq0$ 且逐项 $0\le s_{ij}\le1$。还可直接算出
$$
    m_i=d_{\delta_i|w},\qquad
    \sum_i\mu_i m_i=\Delta,\qquad
    m_i^2\le s_{ii}\Delta\le\Delta .
$$
最后一步是在 $s$ 的半内积中对 $\delta_i,\mu$ 作 Cauchy。

固定 $i$，取 $p_j=s_{ij}\mathbf1_{\{m_j\le m_i\}}$，$T=\sum_j\mu_j p_j\le m_i$。$T=0$ 时该行无贡献。否则用非负窗
$$
              f_j=w_j p_j/T,\qquad \nu_j=f_j h_j .
$$
直接有
$$
      G(f,w)=1,\quad G(f,f)\le C_0 T^{-\gamma},\qquad
                     d_{f|w}=\sum_j\nu_j m_j\le m_i .
$$
第二式只需先固定一个指标用 (1)。所以[实场定向 (1)](orient.md#结论)给
$$
       s(\nu,\nu)=1-\langle z_f^2\bar z_w^2\rangle/2
                            \le C(C_0 T^{-\gamma}m_i)^{1/3}.
$$
在同一半内积中，
$$
    \sum_{j:m_j\le m_i}\mu_j s_{ij}^2
       =T s(\delta_i,\nu)
       \le T\sqrt{s(\nu,\nu)}
       \le C C_0^{1/6} T^{1-\gamma/6}m_i^{1/6}.
$$
代入 $T\le m_i$ 得 (2) 首式。两个方向一起计覆盖所有项，按 $\mu_i$ 求和，用 $m_i\le\sqrt\Delta$ 即得次式。若先取完整一行，$d_{f|w}$ 只能直接用 $\sqrt\Delta$，会丢掉对小行所需的幂。

## 任意两枚标记与两个自由指标

令 $Z_i=c_i z_i$，$c_i>0$，$K_{ij}=\langle Z_i\bar Z_j\rangle$。取 $K v=v$，$v>0,\ \sum v_i^2=1$，用 $w_i=c_i v_i$，则 $h_i=v_i/c_i,\ \mu_i=v_i^2,\ k_{ij}=K_{ij}/(v_iv_j)$。定义
$$
  S(i,j;f,g)=\frac12\left(
       (Kf)_i(Kg)_j+(Kg)_i(Kf)_j
                     -\langle Z_i Z_j\bar Z_f\bar Z_g\rangle\right),
$$
其中 $Z_f=\sum f_i Z_i$，$\bar Z_f=\sum f_i\bar Z_i$ 也按双线性读。由 (2) 有
$$
       \boxed{\qquad
       \sup_{|f|,|g|\le v}\sum_{i,j}|S(i,j;f,g)|^2
                  \le C C_0^{1/6}\Delta^{\,1+(1-\gamma)/12}.
              \qquad}                                              \tag{3}
$$
事实上 $f=g=v$ 时恰是 (2)。对 $v\le f=g\le3v$，先除以 $\sqrt{f^\top Kf}\in[1,3]$。换窗后的 $h,\mu$ 逐项与原先可比，故 (1) 不变至多差绝对常数。新亏损至多 $3^4\Delta$，因为在同一侧每次提高一根腿的非负系数，另一侧仍保留两枚同窗时，差只增不减。先换好一侧，再换另一侧即可。由平方形式恢复 $f,g$ 两个独立变量，可对 $2v+\tfrac12(t f+u g)$ 在 $t,u=\pm1$ 上取混合差，先对实列，再拆实虚。故 (3) 允许逐格改号，不需窗光滑。

在三维最近邻临界球面[宽纪录的主窗单位](../forecast/spaced.md#结论)下取 $Z_i=(Y_i^1+\mathrm iY_i^2)/\sqrt2$，便是这里的 $K$。先取端点的偶周期热力学极限。格胞行核满足 (1)，$\gamma=\rho/3$，由 $v_i\asymp R^{-3/2}$ 及 $k_{ij}\lesssim d_{ij}^{-\rho}$ 在含对角的距离球上求和即可。结合[交错的四阶切片](../forecast/crossed.md#任意有限分量数)，可在任意色的四阶累积量中留下两个自由指标。用[两对变量的极化](../summable/average.md#两对变量的正性)将各个实色累积量写成三种配对次序下的 $S$ 的固定线性组合即可。令 $\Delta=\eta^4$，有
$$
       \sup_{|F_i|,|H_i|\le v_i}
          \|\operatorname{cum}_4(Y,Y,F^\top Y,H^\top Y)\|_{\rm HS}
                      \ \lesssim_N\ \eta^{\,2+(1-\rho/3)/6}.
                                                                    \tag{4}
$$
确实 (3) 给此指数，交错项在所引证明中选行矩阶 $p>1$ 充分接近 $3/\rho$，则 $\min(1/2,p-1)\ge(1-\rho/3)/3$。由此[有号报告](../forecast/bent.md#设定)的 $\|D_F\|_{\rm HS}$、$\|L_t\|_{\rm HS}$ 均有幂小量，四阶附加项可消去，适用于任意固定有限 $N\ge3$。有限图的 (2)、(3) 不以此处的格点应用为前提。
