# 对称次数的局部方程与线性预测

研究推导，待复核。采用[对称 Bessel 展开](tolerance.md)，取任意有限 $N\ge2$。$\nu$ 是沿第一轴的最大磁化态，$P$ 为整格记录 $(V,b)$ 的律，$r_i$ 是由 $V_i$ 决定的平面半径。记
$$
 C_e=X_iX_j+Y_iY_j,\quad S_e=\sin(\theta_i-\theta_j),\quad
 d_e=\delta_i-\delta_j\quad (e=(i,j)).
$$
若 $q$ 是中性荷，或者 $m_*>0$，写 $R_q=\sqrt{dP_q/dP}$。在这个荷群内 $0<R_q<\infty$ 对几乎每个记录同时成立。

## 精确的离散算子

在 $L^2(P)$ 上置
$$
 (U_q F)(V,b)=R_q(V,b)F(V,b-q).
$$
这些实酉算子满足 $U_pU_q=U_{p+q}$。写 $b_i$ 也表示乘法算子，令
$$
 \mathcal S_e=\frac{U_{d_e}-U_{-d_e}}{2},\qquad
 \mathcal C_e=\frac{U_{d_e}+U_{-d_e}}{2}.
$$
注意这里的实反对称算子对应物理读数 $\mathrm i S_e$。恒等式为
$$
 \boxed{\quad b_i=\frac{\beta}{2}\sum_{j\sim i}
                              r_i r_j\,\mathcal S_{ij}1 .\quad}    \tag{1}
$$
于是
$$
       (b_i-q_i)R_q=\frac{\beta}{4}\sum_{j\sim i}r_i r_j
                         (R_{q+d_{ij}}-R_{q-d_{ij}}).               \tag{2}
$$

证明先看沿第一轴加 $H$ 场的有限周期图，把各点场也作对称展开，系数 $I_{|n|}(H r_i/2)$。在[两份赋值](plane.md#实际的记录律)中只把第一份的普通边 $e$ 的赋值由 $m$ 改成 $m-1$，对原表乘上的比为 $a_{e,m-1}/a_{e,m}$。给定 $V$ 和公共净次数 $b$ 后平均此比，得到单份系数比 $A_V(b-d_e)/A_V(b)$。同样可改为 $m+1$。将后一比从前一比中减去再乘 $\beta r_i r_j/4$，所得是该边第一份的有符号平均次数，因为
$$
        t(I_{m-1}(t)-I_{m+1}(t))=2m I_m(t),\quad I_{-m}=I_m.
$$
用同一计算处理单点场，求和给 (1) 的有限图版本，另有场项。

两种场展开的原点极限相同，理由是场的实际幂次均值至多 $H$，净次数绝对值不超过它。有限图中每一比乘记录律得到两次平移的平方根乘积测度，沿任意子列的极限由相应的全格亲和测度支配，见[单位荷的传递](tolerance.md#从单位荷传递等号)。对每个允许的荷，极限总质量恰等于全格亲和度，故逐测度相同。场项的总绝对均值为 $O(H)$。普通 $b_i$ 的二阶矩有界，下节也会直接算出。因此乘任一有界连续局部测试后通过极限，即证 (1)。用 $U_q$ 作用得到 (2)，等式右侧在 $L^2$ 中，左侧按函数等式理解即可。

## 次数的特征函数

任取有限支撑实表 $t$。精确地有
$$
 \mathbb E_P e^{\mathrm i\sum_i t_i b_i}
     =\nu\exp\left[
          \beta\sum_{e=ij}\left(\cos\frac{t_i-t_j}{2}-1\right) C_e
                 \right].                                           \tag{3}
$$
在有限图把第一份角加上 $t_i/2$，第二份角减去 $t_i/2$，展开后两份净次数相同就得左边。合并两份指数，场项改变的因子另为 $H(\cos(t_i/2)-1) X_i$。送 $H\downarrow0$ 得 (3)，各有限坐标在任意固定复紧集上也可过极限，因只改有限多条边。

对 $t=0$ 求导得
$$
 \mathbb E b_i=0,\qquad
       \mathbb E\left|\sum_i t_i b_i\right|^2
          =\frac{\beta}{4}\nu(C_{0,\mathbf e_1})
                         \sum_{i\sim j}^{\rm 无向}(t_i-t_j)^2.       \tag{4}
$$
在零磁化点 $\nu(C_{0,\mathbf e_1})=2G_\beta(\mathbf e_1)/N>0$。$b_i$ 与所有只读 $V$ 的有界函数正交，由两份赋值同时反号即可。因三维点容量严格正，
$$
 \inf_{\substack{t_0=1\\|\operatorname{supp}t|<\infty}}
           \mathbb E\left|\sum_i t_i b_i\right|^2
      =\frac{\beta\nu(C_{0,\mathbf e_1})}{4\mathcal G(0)}>0,
 \qquad
 \mathcal G(0)=\int_{[-\pi,\pi]^3}
            \frac{d^3k}{(2\pi)^3\,2\sum_a(1-\cos k_a)} .
$$
这用有限盒 Dirichlet 格林函数在原点的值趋于 $\mathcal G(0)$，或直接对 Fourier 变换用 Cauchy 再截断最优格林核。因此即使允许在常系数线性预测上再加任意只读 $V$ 的平方可积函数，也无法由其余次数在线性均方意义下恢复 $b_0$。而零磁化时的[数刚性](tolerance.md#结论)给出精确的可测恢复。两种恢复的差异已在所有正逆温的无序区出现。

## 逐记录的三角比较

令 $\mathfrak g_V(i,j)$ 是只保留角变量的自由极限 XY 二点，角边强度取 $\beta r_i r_j/2$。它只看 $V$，是有限自由子图二点的上确界。对任意有限格点 $i,j,l$ 有
$$
 \boxed{\qquad
 \mathfrak g_V(i,j)^2
    \le R_{d_{ij}} R_{d_{ji}}\le1,\qquad
 R_{d_{ij}}R_{d_{jl}}\le R_{d_{il}} .
 \qquad}                                                             \tag{5}
$$
当 $m_*>0$ 时，右侧三角式中也可把某个顶点取为共同的鬼点 $\partial$，规定 $\delta_\partial=0$。

先在正场有限图中，$A_V(b)$ 正比于上述半强度角模型在场 $H r_i/2$ 下的带荷配分，因只取一份 Fourier 系数。把场边接到同一鬼点后，每个净次数表以鬼点电荷补成中性。用[带荷余图比较](../../../ising-to-o-n/work/infrared/charged.md#条件下界)即得三角式与第一式。左端中任一固定有限自由子图上的半强度无场二点均可作下界，因 Ginibre 允许删去鬼点和图外边。

明确通过极限的理由。以 $P_j$ 表有限记录律在全格的补零延拓，$R_{j,q}$ 为相应的系数比。对固定允许的 $q$，有
$$
   P_j\Rightarrow P,\qquad R_{j,q}P_j\Rightarrow R_q P,\qquad
        \int R_{j,q}^2\,dP_j=1=\int R_q^2\,dP .
$$
中间一项的局部极限已在 (1) 的证明中说明。以有界连续局部函数 $F$ 在 $L^2(P)$ 中逼近 $R_q$，则 $\int(R_{j,q}-F)^2\,dP_j$ 趋于同一极限误差。故任意有限列此类比和记录本身有联合依分布收敛。对每张固定子图传递闭不等式，再取可数上确界即得 (5)。

特别在 XY 中，固定 $o$，令 $v_i=R_{d_{io}}$。相邻位置上
$$
                 R_{d_{ij}}\le v_i/v_j\le 1/R_{d_{ji}} .
$$
这给 $\log v_i-\log v_j$ 的任意固定阶指数矩上界，一致于 $o$ 和格边。确实乘积下界只需一条边，单个 $R_{d_{ij}}$ 在任意固定次数的 $L^p$ 中有界，可用上述给定记录后的一条边比值、Jensen 与[局部表达式](plane.md#实际的记录律)的阶乘尾。对固定 $t>0$，$I_{m-1}(t)/I_m(t)\le 2m/t+1$ 对 $m\ge1$ 成立，其余比同样有线性上界。三角比较并未使这些局部增量的和在无穷远保持有界。
