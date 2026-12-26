# 每个有限分量数的整核饱和矛盾

**研究推导，待复核。** 用[条件判别式](satellite.md)的三维最近邻零场单位球面模型和[偶周期磁化率端点](../../continuity/endpoint.md)的周期选态，先热力学后格距。固定有限 $N\ge3$，在 W 和可积二荷纪录的共同子列上有
$$
        \boxed{\qquad K\not\equiv 4\alpha^2 G^2.\qquad}             \tag{1}
$$
磁谱允许任意正 Yukawa 混合。这包括三分量，且统一证明无需[改色的压力界](pressure.md)及[四轴的磁预测调整](four.md)。未从 (1) 得出 $K=2\alpha^2G^2$。

反设整张分离核饱和。取 $Y,Z$ 两根正交轴，记
$$
 \begin{gathered}
      U=YY^\top-ZZ^\top,\qquad T=\operatorname{diag}
               (1,1,-2/(N-2),\ldots,-2/(N-2)),\\
      Q_i=\tfrac\alpha2{:X_i^2:},\qquad Q_A=Q_Y+Q_Z,\qquad
      D_U=Q_Y-Q_Z+E_U,\qquad
      D_T=Q_A-\tfrac2{N-2}\sum_{i\perp A} Q_i+E_T ,
 \end{gathered}
$$
$A$ 为前两轴组成的平面，末项求和沿其余基轴。关键是负侧的 $D_T$ 可在格点只读负侧的平面外真实坐标，因为
$$
              s^\top T s=1-\tfrac N{N-2}\sum_{i\perp A}s_i^2 .
$$
另记 $P=(Y+\mathrm i Z)/\sqrt2$ 为圆复磁场。

## 隔面的局部取积

取 $u,v$ 分别是严格正、负侧的非负非零光滑紧支窗。用[合格半径和局部核 (1)–(2)](read.md#两份局部读数)的 $k_r=\eta_r/(2\alpha S_r)$，取 $\eta$ 径向，支在 $1/2<|x|<1$。写
$$
 B_r(H,L)=\iint u(x)k_r(x-y)H(dx)L(dy),\qquad
                 \dot B_r=B_r-\mathbb E B_r .
$$
合格半径上 $S_r\asymp G(r)\to\infty$。对每个 $0\le\Psi\le1$，为 $D_T(v)$ 的有界连续函数，有
$$
 \lim_{r\downarrow0}
  \mathbb E\!\left[\Psi\left(
        \dot B_r(D_U,D_U)-2 Q_A(u)\right)\right]=0 .                \tag{2}
$$

确实，给固定 $r$，用[判别式的线性化 (5)](satellite.md#线性化)。$\Delta=0$，格点 $F_R$ 取 $\Psi$ 的原格点版本。用同一个平面内的旋转和反射，$D(x)\overline{D(y)}$ 的配对恰给 $D_U(x)D_U(y)$ 的两倍。两边乘 $u(x)k_r(x-y)$ 积分。反射范数在所用正侧分离紧集有统一上界，故可传递到格距极限。具体可将各点先换为小概率窗，误差由条件判别式的反射平方 (2) 及分离四点连续性一致趋零。对平滑后的乘积用联合收敛和固定高矩，再用反射平方撤去平滑。或直接把支在分离紧集上的光滑联合测试分成单窗积，按同一反射上界及有界 $\Psi$ 控制一致逼近的误差。

于是
$$
 \left|\mathbb E\Psi\left[2\dot B_r(D_U,D_U)
       -8\alpha^2\iint u(x) k_r(x-y)G_{xy}
                         {:P(x)\overline{P(y)}:}\,dx\,dy\right]\right|
                  \le 4\alpha^2\iint u(x) k_r(x-y)h_x h_y\,dx\,dy .
$$
右端为 $O(1/S_r)$。左端磁项因 $2\alpha k_rG$ 是近似单位，含外部系数的整项在二阶范数趋于 $4Q_A(u)$。这里 $:P\bar P:=( {:Y^2:}+{:Z^2:})/2$，近似的二阶收敛仅用 $G$ 的局部二阶平移连续性。除以二即得 (2)。

## 单独保留余项

可以沿一条合格列取
$$
                   \dot B_r(E_U,E_U)\rightharpoonup W_u
                            \qquad\text{于二阶空间}.               \tag{3}
$$
这个变量只读余项。说明不依赖维数的界。由饱和及[第一处不同阶数 (1)](../duplicate/square.md#逐阶比较)，平面复二荷的两正两负四点逐点不超过两份独立 Wick 平方之和的相同矩。实部四点为这些项的非负组合，其它项因颜色荷不平衡消失。用非负的 $u k_r$，二点值又一致，扣去同一均值的平方即得
$$
    \|\dot B_r(D_U,D_U)\|_2^2
             \le\|\dot B_r(Q_U+Q'_U,Q_U+Q'_U)\|_2^2 .
$$
$Q_U=Q_Y-Q_Z$，撇为独立副本。四点积分去对角用[可积窗的去对角](../polar/all.md#双平滑恒等式)。按[局部 Wick 积 (6)](trace.md#单独恢复余项的一次迹)的计算，对一份磁平方有
$$
                  \dot B_r(Q_U,Q_U)\longrightarrow Q_A(u)
                                     \qquad\text{于二阶范数}.
$$
两份不同副本的混合项趋零，磁平方和 $E_U$ 的混合项也趋零。所引计算对这里的单半径直接适用，混合二阶误差至多 $C r^3G(r)^2$，只用无迹二点及独立性。故 (3) 的左边有界，取弱聚点即可。这个论证只用一个平面，没有调用额外三根色的删圈公式。

合并 (2)–(3)，得到
$$
           \mathbb E[\Psi W_u]=\mathbb E[\Psi Q_A(u)]              \tag{4}
$$
对全部前述 $\Psi$ 成立。同一弱聚点可用于全部测试。

## 两种极点

在 (4) 取 $\Psi=e^{tD_T(v)}$，先有界截断再放开。对足够小的 $t>0$ 可按二阶范数这样做，由[余项的全部指数矩](cap.md#结论)及磁平方的小指数矩即可。除以相应的配分，按[磁场与余项独立](../frequency/residual.md#等式)并分开各根磁轴，有
$$
        \frac{\mathbb E[W_u e^{t E_T(v)}]}{\mathbb E e^{t E_T(v)}}
            =\frac{\mathbb E[Q_A(u)e^{t Q_A(v)}]}{\mathbb E e^{t Q_A(v)}} .
                                                                    \tag{5}
$$
左边在整个实轴上实解析，因为 $W_u$ 为余项可测的二阶量，配分在实轴严格正。右侧设 $B=\sqrt vG\sqrt v$，$g_x(y)=\sqrt{v(y)}G(x-y)$。在 $0<t<t_*=(\alpha\|B\|)^{-1}$ 的区间为
$$
             \alpha^2 t\int u(x)
                        \langle g_x,(I-\alpha t B)^{-1}g_x\rangle dx .
$$
用[高斯二次型换权](../onset/reflection.md#反侧的指数倾斜)，两根相同轴各给一半。$B$ 是非零正半定 Hilbert–Schmidt 算子，核逐点非负，最大特征值的单位特征函数可取非负，因而与每个 $g_x$ 的内积严格正。故此实解析函数在 $t\uparrow t_*$ 时发散。(5) 由实解析性延拓到整个 $(0,t_*)$，矛盾。这证明 (1)。
