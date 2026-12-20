# 有符号四阶矩阵与转动场腿时的迹方差

固定整数 $N\ge2$，令 $n=N-1$。在有限铁磁单位球面图上写 $S_w=\sum_i w_i\sigma_i$，$w$ 是任意实列。零场时记 $C_{ij}=\sigma_i\cdot\sigma_j$，$g_{ij}=\mathbb E C_{ij}$。有符号判据为
$$
    Q_{ab}(w)=g_{aw}g_{bw}
             -\frac N2\operatorname{Cov}(C_{ab},|S_w|^2)\ge0 .      \tag{1}
$$
这里 $g_{aw}=\sum_i g_{ai}w_i$，$a,b$ 是不同点。它蕴含[任意两键的锐夹逼](../../dimer-hit/direct.md#结论)。在 $N=2$ 已有[十二点环反例](../../dimer-hit/cubic/xy-cycle.md)，下述等价性和必要条件在该维也适用。

## 三种检验等价

对同一个 $N$，下列三项等价。

1. 任意零场有限图、任意 $a,b,w$ 满足 (1)。
2. 任意有限图上给每点非负同轴场，允许拆成若干条场腿。把各腿在同一个平面内分别转过 $t v_\ell$，$v_\ell$ 为任意实数，场强不变。令
   $$
      V_t(w)=\mathbb E_t|S_w|^2-|\mathbb E_t S_w|^2 .
   $$
   则对所有 $w$，
   $$
                                  V''_0(w)\ge0.                      \tag{2}
   $$
3. 在非负同轴场 $h_i X_i$ 下，记 $Y$ 为任一垂直轴，
   $$
       m_i=\mathbb E X_i,\qquad
       K_{ij}=\mathbb E Y_iY_j-\operatorname{Cov}(X_i,X_j).
   $$
   对任意图、$w$ 及 $m_b>0$ 的点 $b$，
   $$
      -\partial_{h_b} V_0(w)
            \ \ge\ \frac{n^2}{2N m_b}(K w)_b^2 .                     \tag{3}
   $$
   这里 $V_0$ 表示当前场对齐，不是撤去外场。

第二项只检验各同轴场腿分为两组，分别取速度 $0,1$，也有同样的等价性。第一项只须在已有正强度的真键上检验，因为可送新增键强趋零。第二项与[两键正关联的刚度判据](stiffness.md)使用同一转角，但读数是中心化后的任意有符号方差。

### 从方差到零场矩阵

在任意原图的 $a,b$ 点各加一条强度 $\epsilon$ 的场腿，夹角为 $t$。记单位方向为 $p,q$。整体旋转给出
$$
 \begin{aligned}
 \mathbb E_t S_w
    &=\frac{\epsilon}{N}(g_{aw}p+g_{bw}q)+O(\epsilon^3),\\
 \mathbb E_t |S_w|^2
    &=\mathbb E_0^{\rm free}|S_w|^2
       +\frac{\epsilon^2}{N}(p\cdot q)
                    \operatorname{Cov}_{\rm free}(|S_w|^2,C_{ab})
       +O(\epsilon^4).
 \end{aligned}
$$
右侧均用原零场律。第二式中每条腿的平方项与 $|S_w|^2$ 的协方差为零，由单位长度及整体旋转即得。余项可作两阶角导数。因此
$\lim_{\epsilon\downarrow0}\epsilon^{-2}V''_0(w)=2Q_{ab}(w)/N^2$，证明第二项推出第一项。

### 从零场矩阵到两组场腿

把两组场腿分别接上一颗额外自旋 $p,q$，另加作用 $L p\cdot q$。给定 $p,q$ 的内图条件下写 $c=p\cdot q$，
$$
  \mathbb E[S_w\mid p,q]=a(c)p+b(c)q,\qquad
  \operatorname{trVar}(S_w\mid p,q)=T(c).
$$
这些函数可取为 $[-1,1]$ 上的光滑函数。事实上先对内点作球面偶矩配对。无插入的分子是 $c$ 的幂级数，有一根向量腿时它必须抵达端点 $p$ 或 $q$，余下仍按 $c$ 的幂级数计算。插入 $|S_w|^2$ 也一样。在有限复盘上的绝对收敛由给各场腿乘常数、$w$ 取绝对值后的指数级数保证。实轴所用闭区间上分母严格正。

选择实数 $A_L,B_L$ 使
$R_L=S_w-A_Lp-B_Lq$ 与 $p,q$ 的点积期望都为零。具体地，
$$
 A_L\pm B_L
   =\frac{\mathbb E_L[(a(c)\pm b(c))(1\pm c)]}
          {\mathbb E_L[1\pm c]} .
$$
这里 $p,q$ 已按全图零场律积分。按[强边极限 (5)](stiffness.md#从真键到端角)，$L(1-c)$ 的各阶矩收敛至形状 $n/2$、率一的 Gamma 律相应矩。特别 $A_L\to a(1)$、$B_L\to b(1)$。上式的两种符号都需要，因两端将同向，普通线性回归的一个特征值正趋于零。

(1) 作用于 $R_L$ 和新键得到
$$
   0\ge \operatorname{Cov}_L(c,|R_L|^2)
       =\operatorname{Cov}_L\big(c,T(c)+
             |(a(c)-A_L)p+(b(c)-B_L)q|^2\big).
$$
模方项作为 $c$ 的函数有一致有界的二阶导数，且在一处的一阶导数趋于零。因此乘 $L^2$ 后取极限有 $0\ge n T'(1)/2$。取 $c=\cos t$ 即得 (2)。

任意 $v$ 先减去共同常数并缩放到 $[0,1]$，这两项操作不改变所求符号。给每一腿按[保持场长的辅助自旋](stiffness.md#从两个端角实现任意实位移)实现速度 $v_\ell$。按该处的归一化收敛，方向速度为 $v_\ell$，二阶角加速度为零，配分及带 $S_w,|S_w|^2$ 的积分都连同两阶角导数收敛。由两组场腿的结论得到全部 (2)。

### 只用一个场增量

在零场图中钉住 $a$ 于 $X$ 轴，余下图有场 $h_i=J_{ai}$。所有同轴非负场图都可这样实现。写 $W=S_w+r\sigma_a$，其中 $w$ 只支撑在余下图上。令 $x=\langle W\cdot\sigma_a\rangle=m_w+r$，$H_{ij}=\operatorname{Cov}(X_i,X_j)$。有
$$
 \begin{aligned}
   \langle W\cdot\sigma_b\rangle&=m_b x+N(H w)_b+n(Kw)_b ,\\
   \operatorname{Cov}(C_{ab},|W|^2)&=\partial_{h_b} V_0(w)+2x(Hw)_b .
 \end{aligned}
$$
于是
$$
             Q_{ab}(w+r e_a)
          =m_b x^2+n x(Kw)_b-\frac N2\partial_{h_b}V_0(w).
$$
当 $m_b>0$，对 $r$ 取最小值恰得到 (3)。$m_b=0$ 时可在 $b$ 上加一小正场，先回到 (1) 再取极限。正场时 $m_b>0$ 可用单点场的严格正方差和零场时沿轴非负均值得出。至此三种检验等价。
