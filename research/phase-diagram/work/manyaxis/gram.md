# 耦合矩阵只占四个方向时，任意强度的四轴重采都有一致谱隙

**研究推导，待复核。** 取真实分量数 $N\ge5$。在任一有限图上，单位球面零场，作用为
$\tfrac12\sum_{ij} J_{ij}s_i\cdot s_j$。允许任意补对角。若有一种补法使
$$
                J=V V^{\mathsf T},\qquad
                         r=\operatorname{rank}J\le4,
$$
则不要求谱顶有界，不要求各测试同号，甚至不要求非对角项同号。结论与[正定谱顶条件](margin.md)是两种不同的充分条件。

## 结论

给定目标平面 $P$，选固定的互补正交坐标。以 $K_{ij}$ 表示同时在全图激活 $P$ 和其中两根轴的条件重采。则有
$$
       \boxed{\quad \operatorname{Var} F
               \le C_N\sum_{i<j}\|(I-K_{ij})F\|_2^2
                    \quad}                                         \tag{1}
$$
对一切平方可积 $F$ 成立。常数只读分量数。特别，对任一非负窗的单次全连接，可从任意弱加到任意强，不要求只在均场临界点的一侧。下面先给正定阵上的一条方差式，再控制任意四轴更新后能读出的共同信息。

## 正定阵上的方差式

在 $r$ 阶实正定阵上，取概率密度正比于 $e^{-\mathcal V(R)}$，$\mathcal V$ 为光滑凸函数。对称阵方向 $B$ 上记
$$
   \mathcal H_R(B)
        =\partial_B^2\mathcal V(R)+
                       \operatorname{tr}(R^{-1}B R^{-1}B),\qquad
   D_f(R)=\sup_{B\ne0}\frac{|\partial_B f(R)|^2}{\mathcal H_R(B)} .
$$
则有
$$
                   \operatorname{Var} f\le(1+8r) E D_f              \tag{2}
$$
先对有界光滑函数。特别在密度没有正的行列式幂时，也能在分母里补上第二项。

沿任意紧线段 $R(t)=R_0+tB$，$\alpha\le t\le\beta$，置
$l(t)=\min(t-\alpha,\beta-t)$。从 $R(t)\pm l(t)B\succeq0$ 得
$$
             \operatorname{tr}(R^{-1}B R^{-1} B)\le r/l(t)^2 .
$$
给这条弦的密度额外乘上任何非负仿射函数的非负整数次幂，写归一密度为 $\rho=e^{-U}$，则 $U''\ge\partial_B^2\mathcal V$。先限于内部紧段。为该一维分布令
$$
       H(t)=\rho(t)^{-1}\int_\alpha^t (f-Ef)\rho,\qquad
                      H(\alpha)=H(\beta)=0 .
$$
端点按当前所取紧段理解。展开 $H'-U'H=f-Ef$ 的平方并分部，得
$$
    \operatorname{Var}f=\int(H'^2+U''H^2)\rho,\qquad
    \int|(H\sqrt{\rho})'|^2
         =\int(H'^2+U''H^2/2-(U')^2 H^2/4)\rho
         \le\operatorname{Var} f .
$$
对两端各用一次一维 Hardy，得到 $\int H^2\rho/l^2\le8\operatorname{Var} f$。再对
$\operatorname{Var} f=-\int f'H\rho$
用 Cauchy，便得弦上的 (2)，因为 $|f'|^2\le D_f\,(U''+r/l^2)$。端点零密度可由紧段穷竭处理，$D_f$ 始终按原矩阵方向读取。

在正定锥内先取紧凸体。若 (2) 失败，中心化 $f$，置 $D=f^2-(1+8r)D_f$，则 $E D>0$。给定 $M>\|f\|_\infty$，两个积分 $E(D\pm Mf)$ 同时严格正。按[弦定位](../../../ising-to-o-n/work/ising-ii/annulus/chord.md)对乘完整密度的两函数用 Kannan–Lovász–Simonovits 定位引理，取一条弦及同一仿射权幂使两个归一积分仍严格正。可以在体外置零、边界置充分小的负值，再在截回弦时恢复连续代表。对这份弦律有
$0<E D,\ M|Ef|<E D\le\|f\|_\infty^2$，
故 $(Ef)^2<E D$，与弦上的 (2) 矛盾。最后用 $\varepsilon I\preceq R\preceq\varepsilon^{-1}I$ 穷竭。$r=1$ 时直接用一维证明。这里不需把矩阵锥边界处的法向条件转写成所有切向导数都消失。

## 高斯场与可见投影

取 $V$ 有 $r$ 列，行向量记为 $v_i^{\mathsf T}$。$r=0$ 已由[乘积下的四轴谱隙](margin.md#同一个平面同时用于所有点)解决。引入 $r$ 行 $N$ 列标准高斯阵 $H$，联合参考律乘
$$
                        \exp\sum_i v_i^{\mathsf T}H s_i .
$$
给定 $H$ 后自旋独立，各自受任意实线性场。积分掉自旋，令 $R=H H^{\mathsf T}$，有
$$
   \mathcal V(R)=\tfrac12\operatorname{tr}R
          -\tfrac{N-r-1}{2}\log\det R
          -\sum_i L_N(v_i^{\mathsf T}R v_i),\qquad
   L_j(t)=\log\Phi_j(\sqrt t)
                                                                    \tag{3}
$$
使 $R$ 的密度正比于 $e^{-\mathcal V}$。这由高斯 Gram 阵的 Wishart 密度给出。给定 $R$ 后 $H=R^{1/2}O$，$O$ 的行正交并均匀取向。因 $r\le4,\ N\ge5$，行列式幂非负。

用两个单球面估计，
$$
          c_j(1+t)^{-3/2}\le -L_j''(t)
                                   \le C_j(1+t)^{-3/2}
                                 \qquad(j=4,N).                     \tag{4}
$$
在紧区间，$\Phi_j(\sqrt t)$ 的导数系数与原级数系数的比为 $1/[4(j/2+k)]$，严格下降，所以 $L_j''<0$，零点也可直接展开。在无穷远，令 $x=\sqrt t$，$m_j(x)=\partial_x\log\Phi_j(x)$。单轴投影 $u$ 在场下有 $x(1-u)$ 的任意固定阶矩一致有界，由其密度 $e^{xu}(1-u^2)^{(j-3)/2}$ 可见。故 $m_j(x)\to1$，$m_j'(x)=O(x^{-2})$，代入
$-L_j''(t)=(m_j(x)-x m_j'(x))/(4x^3)$ 即得。于是 (3) 凸，且
$$
       \mathcal H_R(B)\ge
          \operatorname{tr}(R^{-1}B R^{-1}B)
           +c_N\sum_i \frac{(v_i^{\mathsf T} B v_i)^2}
                              {(1+v_i^{\mathsf T}R v_i)^{3/2}}.     \tag{5}
$$

固定一个可见的 $k=N-4$ 维空间，取前 $k$ 根轴。令 $A$ 为 $H$ 的前 $k$ 列，实际投影表记为 $z$。给定 $R$ 后，$A$ 的密度是
$$
       C_{N,r}(\det R)^{-k/2}
       \det(I-R^{-1/2}A A^{\mathsf T}R^{-1/2})^{(4-r-1)/2}
             \mathbf1_{\{A A^{\mathsf T}\prec R\}} .
$$
可先抽高斯的前 $k$ 列，再用剩余四列的 Wishart 密度对 $R-A A^{\mathsf T}$ 分解，指数部分只读 $R$。这里需要 $r\le4$，才能让这个剩余阵有普通正定密度。

## 在给定 Gram 阵后只用中间一部分方向

不必在整个投影边界上求似然导数。给定 $R$，暂将 $A$ 的密度换成
$$
          q_R(A)=C'_{N,r}(\det R)^{-k/2}
                    (1-2\operatorname{tr}(R^{-1} A A^{\mathsf T}))_+^4.
                                                                    \tag{6}
$$
归一常数不读 $R$，并且相对于原条件密度有统一上界，只依赖 $N$，因为 $r\le4$。给定 $R,A$ 后仍按真实律抽 $z$。记这份修改后的条件核为 $\mathcal P_R$。

对任一对称方向 $B$，这份 $(A,z)$ 核的对数密度导数的平方均值满足
$$
        E_{\mathcal P_R}|\partial_B\log \mathcal P_R(A,z)|^2
                                              \le C_N\mathcal H_R(B).
                                                                    \tag{7}
$$
对于 (6)，令 $D=R^{-1/2}A$，$C=R^{-1/2}B R^{-1/2}$，导数为
$$
          -\tfrac k2\operatorname{tr} C
                     +\frac{8\operatorname{tr}(C D D^{\mathsf T})}
                                    {1-2\operatorname{tr}(D D^{\mathsf T})}.
$$
平方积分至多 $C_N\|C\|_{\rm HS}^2$。给定 $R,A$ 后，每个 $z_i$ 的密度相对于原球面投影先验为
$$
        \exp\big(v_i^{\mathsf T}A z_i+
                     L_4(x_i t_i)-L_N(s_i)\big),
       \quad
      s_i=v_i^{\mathsf T}R v_i,\quad
      x_i=v_i^{\mathsf T}(R-AA^{\mathsf T})v_i,\quad t_i=1-|z_i|^2 .
$$
这里 $s_i$ 在此公式中是场长平方。因隐藏方向积分只读其长度，这些 $z_i$ 仍条件独立。每项的对数密度导数均值为零。平方均值也等于负二阶对数导数的均值，至多
$$
           (v_i^{\mathsf T} B v_i)^2 E[t_i^2(-L_4''(x_i t_i))].
$$
由 (6) 有 $x_i\ge s_i/2$，故 (4) 使此项至多
$C_N(v_i^{\mathsf T} B v_i)^2/(1+s_i)^{3/2}$。独立求和并用 (5)，便得 (7)。

## 从共同信号到谱隙

先取整体旋转不变的有界读数 $F$，记 $f(R)=E[F\mid H]$。由旋转不变性，这确实只依赖 $R$。给投影 $z$ 的任一有界函数 $g$，取 $\bar g(R)=E_{\mathcal P_R}g(z)$。由 (7) 和 Cauchy，
$$
          |\partial_B\bar g|^2\le
                C_N\mathcal H_R(B) E_{\mathcal P_R}(g-f(R))^2.
$$
条件密度的截断边缘有足够阶的消失，或先把 $g$ 用连续有界函数逼近，可直接在内部求导。由 (2)、(6)，
$$
 \begin{aligned}
      \operatorname{Var} \bar g
         &\le C_N E_{\rm true}(g(z)-f(R))^2,\\
      E(\bar g-f)^2&\le C_N E_{\rm true}(g(z)-f(R))^2 .
 \end{aligned}
$$
这里 $R$ 一律保留真实分布。故
$$
          \operatorname{Var} F\le
              C_N\big(E\operatorname{Var}(F\mid H)
                                      +E(F-g(z))^2\big).
$$
令 $g$ 为原图对 $z$ 的条件均值。第二项是一份四轴重采能量，因 $F$ 不变，所有四维空间给同样的能量。第一项按[任意实场下的独立点](margin.md#同一个平面同时用于所有点)在给定 $H$ 后估计，再忘记条件中的 $H$，也至多为常数倍同一能量。

最后对一般 $F$ 先作全体共同正交平均 $G F$。由[共同转动](column.md#逐轴归纳)，$\|F-GF\|_2^2$ 由 (1) 右侧控制。对 $GF$ 应用上段，用 $GF-F$ 的误差与任一指定块的重采误差相加即可。再由平方可积逼近得 (1)。

若秩超过四，给定 $R$ 后的 $R-A A^{\mathsf T}$ 至多四秩。此时 (6) 没有上述相对上界，不能将同一证明直接移到高秩。
