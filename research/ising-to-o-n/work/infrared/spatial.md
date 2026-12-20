# 空间角流的平滑与逆 Laplace 势

取[互补半径](radius.md)的三维自由柱及两端同向场。原自旋分量数 $N\ge5$。为避免把条件图与原图混淆，本页始终在**原模型**中取期望。本文给出显著传输下的两个必要条件。极低空间频率不足以承担全部配对，同时在一个缓增的平滑尺度以内改变预测，也不足以影响主项。两次平滑的差有空间势表示，单点方差按平滑长度的倒数下降。

## 记号和目标量

在中段内取端距为 $h\asymp n$ 的连续层带，取 $f$ 从左到右由一线性减至零，层带外保持常数。记 $\Lambda$ 为斜率带内从左到右的纵边，以起点坐标编号。这是一张三维长方格，$M=|\Lambda|=A h\asymp n^3$，$D=A/n$。沿用[两个平面条件预测](radius.md#再次取条件和只保留远处半径)的 $u_i,v_i,a_i,b_i$，令
$$
 \begin{aligned}
 y_i&=(a_i-b_i)/2,\qquad H_e=y_i+y_j\quad(e=ij\in\Lambda),\\
 j_e&=J_{ij}(u_i v_j-u_j v_i),\qquad
 w_e=J_{ij}(u_i v_j+u_j v_i),\qquad
 B=\sum_{e\in\Lambda}\mathbf E w_e .
 \end{aligned}
$$
$|H_e|\le1$，$|j_e|\le w_e$。若在 $m_*=0$ 下精确中心出现柱方向上的平移异常，就取[齐次中间场](../ising-ii/prism/uniform.md)和[条件角流](radius.md#剩余信号必须来自任意固定邻域之外)所选的样本。写 $\Gamma=b^2 L^{\mathsf T}K_{\rm full} R$，则
$$
 cD/\log(2n)\le\Gamma\le C D,\qquad
 B\le C h^2\Gamma/b_n,\quad b_n\to\infty,\qquad
         \mathbf E\langle j,H\rangle=(2+o(1))h\Gamma .               \tag{1}
$$
格上的内积均为计数内积。最后一步只要在[边配对式](radius.md#剩余信号必须来自任意固定邻域之外)中去掉两预测的对称部分。由同页 (4) 和 Cauchy，该部分的大小至多 $C\sqrt{\Gamma B}$。

## 对任意边权的白噪声方差上界

对任意确定实数 $t_e$，
$$
 \boxed{\quad
       \mathbf E e^{\langle t,j\rangle}
             \le \exp\{C_\beta\sum_e t_e^2\}.
 \quad}                                                              \tag{2}
$$
在 $T_A,T_B$ 两轴构成的平面内转到两端共同的 $T$ 轴和垂直的 $Y$ 轴。由[物理角流](radius.md#物理角流)，$j_e$ 是相应实际角流乘一个固定系数后给定全部半径的条件期望。只须对实际流证明再作条件 Jensen。加入实际流的实指数后，平面内每条边的耦合矩阵变成一个旋转乘 $\beta\sqrt{1+c^2 t_e^2}$。给定平面外部分，平面内是有共同场方向的铁磁圆周角模型。将边转角全部置零只会增大配分函数，由指数 Fourier 级数的非负系数即得。最后将强度降回原值付出至多 $\sum_e\beta(\sqrt{1+c^2 t_e^2}-1)\le C_\beta\sum_e t_e^2$。这证明 (2)，也给出 $\mathbf E j=0$ 和 $\mathbf E jj^{\mathsf T}\preceq C I$。

令 $\Pi$ 为任何确定性的正交投影。由 (1)、(2)，
$$
      |\mathbf E\langle \Pi j,H\rangle|
                        \le C\sqrt{M\,\operatorname{rank}\Pi}.
$$
故任何秩为 $o(\Gamma^2/D)$ 的空间都可以删去。尤其若 $L_\Lambda$ 为自由边界图 Laplace 算子，可以去掉 $L_\Lambda\le R^{-2}$ 的所有模式，其中 $R/\left(n\log(2n)\right)^{2/3}\to\infty$。这是因为该子空间维数为 $O(1+M/R^3)$，由下文的余弦基可见。

## 沿一根方向平均

取 $\Lambda$ 的一根坐标方向，下面沿此方向的线段作平均。取整数 $l\ge2$，$l\ll n$，每条线上用同一分割，段长在 $[l,2l]$。记 $P_l$ 为段内均值的正交投影。对每段 $I$，把段内全部竖边的端点收成一个连通集，点数不超过 $4l$。如有需要，取层带与两个端面都隔着正比例的空带。

在这一点集内把每点的两个半径平方独立重抽到 $[1/8,1/4]^2$，在任选的一条代表边上计算 $H$，最后平均掉新值。用这个数替代整段的预测，得到 $H^{(l)}$。则
$$
 P_l H^{(l)}=H^{(l)},\qquad |H^{(l)}|\le1,\qquad
   \sum_{e\in\Lambda}\mathbf E[w_e(H_e-H_e^{(l)})^2]
                                     \le C e^{Cl}\Gamma .             \tag{3}
$$
这是[有限邻域重抽](radius.md#有限邻域)及[整块求和](radius.md#先在整块求和)的连通集版本。对每条原边的端点分别以该点为起点，按连通次序重抽，最后在新环境中沿段移到同一个代表点。每次局地比较只付常数，次数与 $l$ 成正比，所选点集的重叠次数有界。故指数代价只需按 $l$ 计。这里**没有**将别处的原始预测拿来与本边的权相乘。

取 $l=l_n\to\infty$，使 $e^{Cl}=o(b_n)$，例如 $l=\lfloor\epsilon\log b_n\rfloor$，$\epsilon>0$ 足够小。由 (1)、(3)，
$$
     \mathbf E\langle P_l j,H^{(l)}\rangle
                              =(2+o(1))h\Gamma .                      \tag{4}
$$
误差至多为 $\sqrt{C e^{Cl}B\Gamma}$。低秩删除仍适用，因为对任意正交投影 $\Pi$，$\mathbf E\|\Pi P_l j\|^2\le C\operatorname{rank}\Pi$。不要求 $P_l$ 与 $\Pi$ 交换。

## 逆 Laplace 势

在纵边组成的三维格 $\Lambda$ 上用普通图梯度 $\nabla$，$L_\Lambda=\nabla^*\nabla$，常数方向的逆规定为零。令 $\Pi_R$ 为 $L_\Lambda\le R^{-2}$ 的投影，取
$$
     (n\log(2n))^{2/3}\ll R\le n,\qquad
        \mathcal P=\nabla L_\Lambda^{-1}(1-\Pi_R)P_l j .
$$
对这个格的每条邻接边 $\mathfrak e$ 和任意实数 $t$，
$$
 \boxed{\quad
      \mathbf E\exp(t\mathcal P_{\mathfrak e})
        \le\exp\!\left(C t^2\frac{1+\log l}{l}\right).
 \quad}                                                              \tag{5}
$$
下面给出在边界也一致的证明。

长度 $n_i$ 的区间上，点取 $x=0,\ldots,n_i-1$，标准正交基为适当归一化的
$\cos(\pi k(x+1/2)/n_i)$，特征值 $4\sin^2(\pi k/(2n_i))$。在三维乘积上，各个基函数的模至多 $C n^{-3/2}$，邻点差至多 $C n^{-3/2}|k|/n$。故 $\nabla L_\Lambda^{-1}\Pi_R$ 每行的平方和至多
$$
 C n^{-3}\sum_{0<|k|\le C n/R} (n/|k|)^2\le C/R .
$$
再乘右侧的 $P_l$ 只会缩小行范数。

记 $G=L_\Lambda^{-1}$。对全逆核有
$$
                 |\nabla_x G(x,y)|\le C(1+|x-y|)^{-2}.              \tag{6}
$$
证明时用热半群的时间积分。单线上无限格的核为
$\int_{-\pi}^{\pi} e^{-4t\sin^2(p/2)} e^{\mathrm i p j}\,dp/(2\pi)$。
对零阶或一阶差分，记其阶为 $a=0,1$，$s=\sqrt{1+t}$，该核差分有界于
$C s^{-1-a}(1+|j|/s)^{-4}$。无衰减因子的界由绝对积分得到，小频率处用 $|\sin(p/2)|\ge |p|/\pi$。有衰减时对 $p$ 分部四次，乘子四阶导数绝对积分至多 $Cs^{3-a}$，因为在 $t\ge1$ 时逐项可由 $C s^{4-a}(1+s|p|)^9 e^{-ct p^2}$ 控制，$t\le1$ 时直接有界。有限区间的自由核由在两个外侧半整数点反射、再作周期 $2n_i$ 的像和给出，可按热方程和初值验证。在 $t\le n^2$ 时像和仍满足同一估计，因为最近距离至少为原点对间距，其余周期尾可求和，$s\le C n_i$。乘三个方向后单次梯度至多为 $C s^{-4}(1+|x-y|/s)^{-4}$，积分即得 (6) 的该段。$t\ge n^2$ 部分直接用上述余弦基，单次梯度至多 $C n^{-4}e^{-ct/n^2}$。这完成 (6)。

对 (6) 在一根线上取绝对值和，若该线与 $x$ 的横向距离为 $d$，所得上界为 $C/(1+d)$。每段取平均后，这条线上的平方和至多为原绝对和平方的 $1/l$。只对 $d\le l$ 的线这样估计，得 $C(1+\log l)/l$；对 $d>l$ 的线按平方收缩和 (6) 直接得 $C/l$。合并低频估计和 (2) 即证 (5)。

## 必须出现的空间变化

由 (4) 和低秩删除，
$$
          (2+o(1))h\Gamma
               =\mathbf E\langle\mathcal P,\nabla H^{(l)}\rangle .
$$
特别是
$$
 \boxed{\quad
       \mathbf E\sum_{\mathfrak e}|\nabla H^{(l)}|^2
       \ge c\frac{\Gamma^2}{D}\,\frac{l}{1+\log l}.
 \quad}                                                              \tag{7}
$$
对任意正的、允许依赖记录的边权 $\kappa_{\mathfrak e}$ 还有
$$
 \left(\mathbf E\sum_{\mathfrak e}
         \frac{|\mathcal P_{\mathfrak e}|^2}{\kappa_{\mathfrak e}}\right)
 \left(\mathbf E\sum_{\mathfrak e}
            \kappa_{\mathfrak e}|\nabla H^{(l)}|^2\right)
                      \ge (4+o(1))h^2\Gamma^2.                        \tag{8}
$$
这两式都只用 Cauchy。这里 (7) 是无权的空间梯度下界，不能直接和[互补半径 (4)](radius.md#再次取条件和只保留远处半径)的带权上界相消。并且即便有较好的无权上界 $C\Gamma$，在 $\Gamma\asymp D/\log n$ 时也还需将平滑长度提高到超过 $\log n\log\log n$ 的阶，或继续改善势的方差估计。
