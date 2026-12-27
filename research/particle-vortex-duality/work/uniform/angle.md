# 对偶角与整数提升的全窗口总变差

**研究推导，待复核。** 对偶角上的乘子可以随格距变动，所含 Fourier 荷数也可以不受控。这里从[真实舍入流的区域比较](weak.md)转向对偶 Poisson 表示，给出另一份全窗口近似。半径所需尺度不变。两份比较是对两个不同边缘的估计，未拼成一份经典联合律。

## 结论

设 $c\ge c_0>0$，$M=M(c)$ 满足 $0<m_-\le R M\le m_+$，并有
$$
            \lambda v^2\ge L_0,\qquad
            v/(R(\log R)^{3/4})\longrightarrow\infty .
$$
在[真实模型的对偶角表示](dual.md#反射空间)用 $Z_x=e^{i\theta_x}, Y_e=c((D\theta)_e-2\pi k_e)$，整数 $k$ 用固定主值角。对应的冻结自由角律有相同的 $Z$，给定角后按各边独立的高斯提升取 $k$。设 $\mathcal W$ 为 $Q_{CR}$ 内任意站与两端在其中的边。每层先送体积，任一周期聚点上有
$$
      \boxed{\quad
         \|\operatorname{Law}_v(Z,k)|_{\mathcal W}
              -\operatorname{Law}_c^{\rm V}(Z,k)|_{\mathcal W}\|_{\rm TV}
             \le C_D\frac{R^2(\log R)^{3/2}}{v^2}+R^{-D} .
        \quad}                                                     \tag{1}
$$
可读所有 $Y$，$D$ 任意固定。这里只读**角侧**概率，真实一次磁通由[带荷字典 (1)](dual.md#反射空间)换回。

## 角侧消列和旋度平方

令 $\ell=\log(2+R),\ L=\lceil A\ell/M\rceil$，$A$ 足够大，$J$ 为接触 $Q_L$ 各边所穿面周围链的并，$T'$ 为把 $J$ 中各列置零的 $T$。撇号律仍在真空。由 Poisson 公式，$J$ 内的角侧 $I_{|(T^\mathsf T k)_l|}(r_i r_j)$ 在关列后成为 $I_0(r_i r_j)$。给定 $r,\theta,k$ 的未归一密度比为
$$
       \mathcal R=\prod_{l\in J}\frac{I_{j_l}(\rho_l)}{I_0(\rho_l)},
      \qquad \rho_l=r_i r_j,\qquad
       j_l=|(T_l,k)|=\frac{|(T_l,Y)|}{2\pi c}.
                                                               \tag{2}
$$
最后一步用未切断的基本方圈 $T_l$ 作用在 $D\theta$ 上为零。置
$$
       B(Y)=\|T_J^\mathsf T Y\|^2,\qquad m_0=E'_0 B,\qquad
       d^2=L^3/(M v^4).
$$
对每个固定 $K$ 和 $|s|\le K/v^2$，
$$
                    1\le E'_0 e^{s(B-m_0)}\le e^{C_K d^2}.         \tag{3}
$$
如[物理面表的消角比较](variance.md#插值)，按先固定层再送周期理解，$m_0$ 在每周期取该周期的值。

为证 (3)，以 $e^{s B}$ 倾斜角测度时，写 $\xi=D\theta-2\pi k$，二次项变为 $\tfrac12(\xi,A_s\xi)$，
$$
                       A_s=c I-2s c^2 T_J T_J^\mathsf T .
$$
物理侧于是用 $X'=n+T'b/(2\pi)$ 和 Maxwell 矩阵 $A_s$。对联络源求两次导数，得该倾斜下的
$$
         \operatorname{Cov}_s(Y)
            =c^2\big(A_s^{-1}-A_s^{-1}\operatorname{Cov}_s(X')A_s^{-1}\big).
$$
注意这里仍以原来的 $c$ 定义 $Y=c\xi$。$A_s-cI$ 的算子范数至多 $C_K v^{-2}$。由[正负矩阵改动的协方差夹逼](block.md#任意方向的小倾斜)，物理侧 $\operatorname{Cov}_s(X')$ 在全段由两个相距 $O(v^{-2})$ 的标量冻结矩阵和 $O(v^{-2})I$ 夹住，端点差逐面至多 $C_K/(M v^2)$。$A_s$ 的两侧乘子用算子范数控制，故每根 $T_l$ 作用的角方差差也有相同上界。对 $s$ 积分即得 (3)。此外 $\operatorname{Cov}_s(Y)$ 的高斯支配版本也成立，具体 $E_s e^{(a,Y)}\le e^{c^2(a,A_s^{-1}a)/2}$，由物理侧特征函数取模。

## 对数权的径向误差

用[弱四次势比较](weak.md#集合和展开)中的站集 $S,S^\circ$、面集 $I$ 及半径偏差 $y_i=r_i^2-v^2$。取
$$
      \Gamma=\{\max_{i\in S}|y_i|\le v\ell^2,\quad
                    \max_{e\in I}|Y_e|\le\ell^2,\quad
                      \sum_{e\in I}Y_e^2\le C_1 L^3\}.
$$
原模型、撇号和上述倾斜的坏集概率至多 $C e^{-a\ell^4}$，分别用[半径块界](radial.md#结论)和角侧高斯支配。角侧与物理侧的半径边缘相同。对 $\Gamma$ 及半径阈值放大两倍的集合，有
$$
      \log(I_{j_l}(\rho_l)/I_0(\rho_l))
          =-j_l^2/(2\rho_l)+O((j_l^2+j_l^4)/v^4).
$$
这是单链特征函数的偶矩展开，$\rho_l E b^2=1+O(1/\rho_l)$，$E b^4\le C \rho_l^{-2}$，且 $j_l\le C\ell^2$。因此
$$
 \begin{gathered}
    \log\mathcal R=-\gamma B(Y)+W+O(L^3\ell^8/v^4),\qquad
               \gamma=(8\pi^2 c^2 v^2)^{-1},\\
          W=\sum_{i\in S} b_i y_i,\qquad
          b_i=(4v^4)^{-1}\sum_{l\ni i,\ l\in J} j_l^2 .
 \end{gathered}                                                     \tag{4}
$$
这里 $b_i$ 为实系数。$\|b\|_\infty\le C\ell^4/v^4,\ \|b\|_1\le C L^3/v^4$，$W$ 在放大集上至多 $C\ell^{11/4}$。撇号下 $S^\circ$ 中每站的全部入射链只剩 $I_0$，故[径向条件密度和分部积分 (4)–(7)](weak.md#参考律中的径向分部积分)逐项适用。具体只把该处的 $e^{2\gamma(B-m_0)}$ 换成 $e^{-2\gamma(B-m_0)}$，$b_i$ 换成 (4) 中系数；两者均与半径积分变量无关，指数矩由 (3) 给出。由此
$$
     E'_0\big[\mathbf1_\Gamma e^{-2\gamma(B-m_0)}|e^W-1|^2\big]
                                  \le o(d^2)+O_N(R^{-N}).
$$
用 (3) 对 $-\gamma,-2\gamma$，以及 (4) 的余项，得
$$
         E'_0\left[\mathbf1_\Gamma
                   |\mathcal R/e^{-\gamma m_0}-1|^2\right]
                              \le C d^2+O_N(R^{-N}).
$$
原概率与撇号各自的坏集小，故两份概率总变差至多 $C d+O_N(R^{-N})$，即便单独的真空因子 $e^{-\gamma m_0}$ 很小。这里只需一阶归一，按[同一个真空常数](relative.md#同一个真空常数)的事件恒等式即可。

## 恢复冻结自由律

撇号下所有接触 $Q_L$ 的对偶边都不出现在剩余的 $I_j$ 指标里。其整数提升在给定角后彼此独立。对这些边先求回 $V_c$，其余外权为正函数且 Fourier 系数非负，第一项由角式，后者由物理侧整数表在外区按散度求和。于是[正外权下的角窗 (6)](threshold.md#正外权与完整整数窗)给 $Q_{CR}$ 内角边缘相比冻结全格自由律误差至多 $C R^3(1+L)^2e^{-ML/10}$。给定角恢复同一整数提升核不增加总变差。选 $A$ 足够大，合并上一步便得 (1)。从有限周期传入固定层聚点时，(1) 先对有界连续测试成立，再用固定窗内的有限测度正则性取总变差；主值角的分界线因单点 Haar 边缘为零测集。
