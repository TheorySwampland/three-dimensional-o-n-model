# 逐点逆末铃与余图的低响应集合

**研究推导，待复核。** 沿[真实删圈较早核](earlier.md)接上[逆向补回一次铃响](../replica/renewal.md#按高度从上向下扫过不同终点胞)。先记一条适合单点扫动的时间公式。

## 指定一点的条件占时

固定有限零场球面图，$N\ge2,\ \kappa=N/2$，平方半径表 $q>0$。抽一条端窗任意的[普通桥](../traceaxis/active.md#普通链的绝对时间)，用 $T_i$ 记在指定点 $i$ 的总实际时间。若触及 $i$ 的质量为正，有
$$
                 T_i/q_i\ \bigm|\ (T_i>0)
                        \ \sim\ {\rm Beta}(1,\kappa).              \tag{1}
$$
这里已对**全部步列**作边缘，不能在给定步列时使用。

为证，记 $H(q)=Z(q)\prod_j q_j^{\kappa-1}$，令 $D=\operatorname{diag}(s)-J/2$，$s_j$ 全部充分大。以 $u\ge0$ 为时间势。根据[带势路径的变换](../twoplane/tilt.md#负二次势和两条路)或直接对裸步列求和，
$$
  \mathcal L_q\left[H(q)\int e^{-u\cdot T}\,d\mu_{w,f}^q\right]
       =\Gamma(\kappa)^{|\mathcal V|}
          (\det D)^{-\kappa}\,
                     w^{\mathsf T}(D+\operatorname{diag}u)^{-1} f .
$$
此处 $u$ 只支在 $i$。固定其余 $s_j$，将 $i$ 行列作 Schur 补，右边依赖 $s_i$ 的形式为
$$
             (s_i-\xi)^{-\kappa}
                     \left[A+\frac{B}{s_i-\xi+u_i}\right],
$$
其中 $A,B,\xi$ 不依赖 $s_i,u_i$。在 $s_i$ 上反演得
$$
       \frac{e^{\xi q_i}}{\Gamma(\kappa)}
       \left[A q_i^{\kappa-1}
          +B\int_0^{q_i}e^{-u_i t}(q_i-t)^{\kappa-1}\,dt\right].
$$
因此送 $u_i\to\infty$ 取出零时间项，扣去后，剩余的变换与 $u_i=0$ 时仅相差 (1) 的 Laplace 因子。该因子不含其余 $s_j$，故对其余参数反演仍成立。各项对正 $q$ 连续，由[有限图单纯形展开](../twoplane/tilt.md#负二次势和两条路)即可，得到 (1)。

特别地，$N=2$ 时有精确损失
$$
  \int(1-e^{-vT_i})\,d\mu^q_{w,f}
    =\frac{2}{q_i}\,d(vq_i) B_i^q(w,f),\qquad
     d(x)=1-\frac{1-e^{-x}}x,\quad d(0)=0 ,                       \tag{2}
$$
因为 $B_i^q(w,f)=\int T_i\,d\mu^q_{w,f}$。$0\le x\le1$ 时 $x/3\le d(x)\le x/2$。

## 逐个终点扫过

现取任意连通有限 XY 图，所有平方半径为正。以 $i=1,\ldots,n$ 枚举 $F_i>0$ 的位置，顺序任意。$w$ 是非负非零窗。逐个读点 $i$ 到达时的核，再在该点加剂量 $v_i\ge0$ 的势，更新到下一点的[删圈图](earlier.md#比较式)。以下 $q^{(i)}$ 和 $G^{(i)}$ 是尚未加本点剂量时的图及其二点，$q_0,G_0$ 为初图及初始二点。写
$$
 \begin{gathered}
 F_{>i}=F\mathbf1_{\{j>i\}},\qquad F_{\ge i}=F_i e_i+F_{>i},
                 \qquad W=G_0(w,F),\\
 P_i=G_0(i,F),\quad \nu_i=F_i G_0(w,i)/W,\quad
  r_i=\frac{G^{(i)}(w,i)}{G_0(w,i)},\quad
  \rho_i=\frac{G^{(i)}(i,F_{>i})}{P_i},\qquad
  \delta_i=\frac{F_i q_i^{(i)}}{P_i}.
 \end{gathered}
$$
这里 $\rho_i$ 只计后面的点，$\delta_i$ 是对角项。设 $l$ 是 $G_0(w,i)/P_i$ 的非空二进档数，记
$$
    \mathbb M X=\sum_i\nu_i\mathbb E X_i,\qquad U=\mathbb M r .
$$
因此 $UW$ 是所有终点在到达时的弱响应之和。另置
$$
    J_i=\frac{d(v_i q_i^{(i)})}{q_i^{(i)} F_i}\,
                 \frac{B_i^{q^{(i)}}(F_{>i},F_{>i})}{G^{(i)}(i,F_{>i})},
$$
空窗时置零。则有
$$
 \boxed{\qquad
    \mathbb M(rJ)\le 1-U,\qquad
    \big(\mathbb M(r\mathbf1_E)\big)^2
             \le 6l\,\mathbb M\big((\rho+\delta)\mathbf1_E\big).
 \qquad}                                                           \tag{3}
$$
第二式允许任意事件列 $E_i$，只须依赖到达 $i$ 时为止的删圈半径历史，包括该时的半径。两式在进一步施加固定的先前剂量后也适用，将 $q_0$ 取作此前删圈所给的图，逐图使用。

第一式只需把 $\mathbb E G^{(i)}(w,F_{\ge i})$ 沿扫过次序作望远镜，首项是 $W$。扣去真实终点 $i$ 后的损失由 (2) 得
$$
        1-U=\frac1W\sum_i\mathbb E
               \frac{2d(v_i q_i^{(i)})}{q_i^{(i)}}
                       B_i^{q^{(i)}}(w,F_{>i}).
$$
由[一访的核上符号](../traceaxis/active.md#一访的矩阵)
$$
   2 B_i^{q^{(i)}}(w,F_{>i})\ge G^{(i)}(w,i)
                 \frac{B_i^{q^{(i)}}(F_{>i},F_{>i})}{G^{(i)}(i,F_{>i})}.
$$
遂得 (3) 第一式。这里对单点步长加势，(2) 已精确计入新增剂量，不必假设最后一次铃响以后的路径仍无新势。

第二式在[同一空间的逐时向量](earlier.md#不同时刻放在同一个空间)中，将每个 $V_i$ 乘 $\mathbf1_{E_i}$。一阶项的该指标保留在原时刻。若 $i<j$，在交叉项中先把 $j$ 的指标舍去，再从 $j$ 的时刻用 Cauchy 积回 $i$。于是[较早时刻 (1)](earlier.md#比较式)首式右边多出较早时刻的指标。按 $G_0(w,i)/P_i$ 的档组求和，在同一档内，取 $h_i=F_i/P_i$，并用 $H_0(i,j)\le G_0(w,i)P_j+G_0(w,j)P_i$。每对异点合并两个次序以后，只须在较早的 $i$ 计 $6\nu_i F_j G^{(i)}(i,j)/P_i$ 乘 $\mathbf1_{E_i}$。同点项计 $2\nu_i\delta_i$ 乘该指标。再对 $l$ 个档求 Cauchy，得 (3) 第二式。

## 两个代数推论

对每个 $\Lambda>0$，由 (3) 取 $E_i=\{J_i\le\Lambda\}$ 有
$$
        U\le \frac{1-U}{\Lambda}
               +\sqrt{6l\,\mathbb M\big((\rho+\delta)
                                            \mathbf1_{\{J\le\Lambda\}}\big)} .
                                                                      \tag{4}
$$
比如若 $J_i\ge \rho_i/\theta$，$0<\theta<1$，则
$$
             U\lesssim (l\theta)^{1/3}+\sqrt{l\,\mathbb M\delta} ,
$$
取 $\Lambda=(l\theta)^{-1/3}$ 即可。

若在同一假设下，对 $0<s\le1$ 还有
$$
       \mathbb M\big(\rho\,\mathbf1_{\{0<\rho\le s\sqrt\theta\}}\big)
                              \le C\sqrt\theta\,s^{1+\alpha},
                           \qquad \alpha>0 ,
$$
则令 $\Lambda=s/\sqrt\theta$，取 $s=(\sqrt\theta/l)^{1/(3+\alpha)}$ 有
$$
             U\lesssim_C
            l^{1/(3+\alpha)}\theta^{1/2-1/(6+2\alpha)}
                                 +\sqrt{l\,\mathbb M\delta}.
$$
这些只是一组充分条件。后一项假设只需控制低响应处的行质量，空的后续窗不作贡献。两项假设尚未在带有旧势的三维角图中验证。
