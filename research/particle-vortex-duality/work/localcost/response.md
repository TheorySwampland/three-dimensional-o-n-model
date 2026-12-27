# 临界磁流相对费用的二次响应

**分析定理，研究推导待复核。** 取任意紧支中性实荷测度 $\rho$，使用[临界相对费用与实压强](relative.md#费用及对偶)。不要求背景磁场处处非零，也不要求 $\rho$ 是点表。这里的二次响应首先指变分对象。

## 结论

固定实 Schwartz 一形式 $F_0$。令 $v_0=v_{F_0}$，$Z_0=Z_{F_0}$ 为[临界磁通方程](endpoint.md#结论)的解，
$$
    W=3c_* |Z_0|(\mathbf1+\widehat Z_0\otimes\widehat Z_0),\qquad
                     \widehat Z_0=Z_0/|Z_0|
$$
在 $Z_0=0$ 时令 $W=0$。以 $\mathcal H_W$ 表按 $\|H\|_W^2=\int H\cdot W H$ 取的实 Hilbert 空间，零权集上的值不计。记 $P$ 为投到紧支光滑梯度的正交补的正交投影，置
$$
          \mathcal C(H,K)=\int (P H)\cdot W(P K).
$$
则有
$$
 \boxed{\begin{aligned}
   \Lambda_\rho(F_0+\delta H)
            &=\Lambda_\rho(F_0)+\delta v_0(H)
                              +\tfrac12\delta^2\mathcal C(H,H)+o(\delta^2),\\
   \frac{v_{F_0+\delta H}-v_0}{\delta}
            &\longrightarrow W P H,\\
   \mathcal C(H,H)&=\inf_{\phi\in C_c^\infty}\int
                              (H+\nabla\phi)\cdot W(H+\nabla\phi).
 \end{aligned}}                                                     \tag{1}
$$
第二式在 $L^{3/2}+L^2(|Z_0|^{-1}dx)$ 的范数中成立，因而也在强缓增分布中成立。对 Schwartz 有界族的 $H$ 一致。$F_0$ 固定时，这是在每个有限维实窗空间上的二阶导数，未假设在改变 $F_0$ 时有统一正的椭圆常数。

定义
$$
 \begin{aligned}
      I_{F_0}(v)&=\mathcal I_\rho(v)-v(F_0)+\Lambda_\rho(F_0),\\
      Q_\delta(w)&=\delta^{-2}I_{F_0}(v_0+\delta w).
 \end{aligned}
$$
在强缓增分布空间有共同紧性的 $\Gamma$ 极限
$$
   \boxed{\qquad
         Q_\delta \xrightarrow{\ \Gamma\ } Q,\qquad
         Q(w)=\tfrac12\int w\cdot W^{-1}w .
          \qquad}                                                  \tag{2}
$$
右边要求 $w$ 无散、在 $W=0$ 处为零、在其余部分按所示平方可积。不满足者取正无穷。允许加任意实 Schwartz 线性项取倾斜极值。

## 二次变分极限

由[相对费用 (3)–(5)](relative.md#场与测试的空间)，基点可改为 $v_0$。写 $E=L^3\cap L^2(|Z_0|dx)$，$E^*$ 为所述和空间。若 $Q_\delta(w)<\infty$，则
$$
        \|w\|_{E^*}\le K\big(Q_\delta(w)^{1/2}
                          +|\delta|^{1/3}Q_\delta(w)^{2/3}\big).
                                                                    \tag{3}
$$
这给共同紧性，且加入实窗项仍然等紧。记 $\Psi(z)=c_*|z|^3$。它的 Hessian 在全空间 Lipschitz，在 $Z_0$ 处为 $W$，故对任意 $H\in E$ 有
$$
   \left|
     \delta^{-2}\int [\Psi(Z_0+\delta H)-\Psi(Z_0)-\delta v_0\cdot H]
                                    -\tfrac12\|H\|_W^2
   \right|\le K|\delta|\int |H|^3 .                                \tag{4}
$$
所有括号均按整体积分。对 $Q_\delta$ 用点态 Fenchel 和任意紧支光滑 $H$，强收敛列的下极限至少 $w(H)-\|H\|_W^2/2$。取上确界就是 (2) 右边，因为若它有限，$w$ 必为 $\mathcal H_W$ 上的有界线性泛函。紧支光滑向量在该空间稠密，由权的局部可积性及先作幅度和支撑截断得到。用 Riesz 表示便得所示逆权条件。无散由有限费用逐列保留。

反向对有限 $Q(w)$ 直接用同一 $w$ 作试值。因 $w=0$ 于零权集，在其余点有 $D^2\Phi(v_0)=W^{-1}$，$\Phi(v)=a_*|v|^{3/2}$。切平面差除以 $\delta^2$ 逐点趋于所求半二次型，并由 $K |w|^2/|Z_0|$ 控制，见[点态比较 (4)](relative.md#场与测试的空间)。故有恢复列。有限费用的 $w$ 写作 $W U$，$U\in\mathcal H_W$，无散恰要求 $U=P U$。所以
$$
        \max_w[w(H)-Q(w)]=\tfrac12\|P H\|_W^2,\qquad w_H=W P H .
$$
这给 (1) 的第一、三行和第二行的强缓增分布版本，因极值点唯一。对任何收敛的 $H$ 列可用相同证明。

## 响应场的范数收敛

令 $D_\delta=(Z_{F_0+\delta H}-Z_0)/\delta$，$D_\delta-H$ 为 $E$ 中的梯度，见[差估计 (2)](endpoint.md#结论)。按[梯度的逼近](relative.md#梯度的逼近)及相对 Fenchel 等号，$D_\delta$ 极小化
$$
          B_\delta(D)=
          \delta^{-2}\int[\Psi(Z_0+\delta D)-\Psi(Z_0)-\delta v_0\cdot D]
$$
于 $H$ 加 $E$ 中的梯度空间。最小值正是 (1) 首行去掉常数、一次项后除以 $\delta^2$ 的数。由三次切平面比较和 $D=H$ 的试值，
$$
               \|D_\delta\|_W^2+|\delta|\int |D_\delta|^3\le K_H .
$$
固定 $D=H+\nabla\phi$，$\phi$ 光滑紧支。用最优处的一次项消去和[对偶的三次切平面比较](relative.md#场与测试的空间)，
$$
     B_\delta(D)-B_\delta(D_\delta)
           \ge c \int |Z_0+\delta D|\,|D-D_\delta|^2 .
$$
确实直接所得的权是 $|Z_0+\delta D_\delta|+|\delta||D-D_\delta|$，控制此处的权。将右边权改为 $|Z_0|$，误差由 Hölder 至多 $K_H|\delta|^{1/3}\|D\|_3+O(|\delta|\|D\|_3^3)$。由 (4) 及最小值的极限，
$$
      \limsup_{\delta\to0}\|D-D_\delta\|_W^2
                \le K(\|D\|_W^2-\|P H\|_W^2).
$$
取 $D$ 在 $\mathcal H_W$ 趋于 $P H$，得 $D_\delta\to P H$。最后 $\nabla\Psi$ 一阶展开后
$$
       \left|\frac{v_{F_0+\delta H}-v_0}{\delta}
                           -W D_\delta\right|
                                  \le K|\delta||D_\delta|^2 ,
$$
右边的 $L^{3/2}$ 范数为 $O_H(|\delta|^{1/3})$。$W D_\delta$ 在逆权二次空间中收敛，故得 (1) 第二行。若 $H$ 随 $\delta$ 在 Schwartz 拓扑中收敛，固定竞争场中的 $H$ 同步变化，证明原样适用。用 Schwartz 有界集相对紧即得所述一致性。

特别当 $\rho=0,\ F_0=0$ 时 $W=0$，二次响应为零，(2) 只有 $w=0$ 有有限费用。这与真空的三次压强一致。
