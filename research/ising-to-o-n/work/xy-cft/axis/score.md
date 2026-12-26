# 反向预测的原格角得分表示

**研究推导，待复核。** 三维最近邻零场自由 XY 在 $\beta_\chi$。下文把[两次预测](reverse.md#相同的观测面)中的第二项变为两侧局部角得分删去全时间磁线性投影后的交叉项。原得分的两侧配对精确为零，全部余项来自这次投影。单靠这个零值还不能比较两项预测的大小。

## 只在一点改变角度

记 $z_x=e^{i\theta_x}$。在格点 $x$ 定义
$$
       L_x=\beta_\chi\sum_{y\sim x}\sin(\theta_y-\theta_x),
            \qquad S_x=z_x(1-i L_x).
$$
只用单位格邻域。对有界单点角度可微读数 $F$ 及其有界导数，单点条件密度给
$$
             \mathbb E[S_x F]=i\mathbb E[z_x\partial_{\theta_x}F].
$$
特别 $\mathbb E[\bar z_y S_x]=\delta_{xy}$，且 $S_x$ 与所有不读 $x$ 的平方可积函数正交。这比只跟磁场线性组合配对强。

用与[复平面磁化](current.md#平面的白化与两个正列)相同的 $|D|^{-1/2}$ 归一，对 $S_{j,y}$ 作横截面和，仍记 $S_j$。在先送 $D\uparrow\mathbb Z^2$ 的配对中，这些量有界于二阶矩，因为不同点之间只有最近邻可能非零。不同层相隔至少二时协方差为零。将 $S_j$ 与全部平面增量 $D_l=M_{l+1}-M_l$ 放在同一个 Hilbert 空间里，按有限表的协方差极限构造。下文投影 $\Pi$ 是投到 $\{D_l:l\in\mathbb Z\}$ 的复闭线性张成，等价于同系数的两个实投影，并不等于真实全部自旋记录的条件期望。

## 正向投影与反向投影

记 $U=1/A$，$B(z)=(1-z)U(z)=\sum_{n\ge0}B_n z^n$。由[白化公式](current.md#平面的白化与两个正列)，$B_n=-u_0 w_n$ 于 $n\ge1$，$B_0=u_0$。有
$$
       Y_j:=\Pi S_j
          =\sum_{n\ge0}B_n\epsilon^+_{j-n}
          =\sum_{n\ge0}B_n\epsilon^-_{j+n}.                          \tag{1}
$$
确实 $\langle D_l,S_j\rangle=\delta_{j,l+1}-\delta_{j,l}$，代入两种残差并用各自的正交基性质即可。若只投到 $\{D_l:l\ge j\}$，则结果为 $u_0\epsilon_j^+$。只投到 $\{D_l:l<j\}$，结果为 $u_0\epsilon_j^-$。每枚白化磁残差因而是一点角得分和的单侧磁线性投影除以 $u_0$。

写 $R_j=S_j-Y_j$。有 $1/B(z)=A_0\sum_{n\ge0}v_n z^n$，其系数不平方可和，故必须注明下列极限的次序。对 $0<\rho<1$ 取
$$
         R_j^\pm(\rho)=A_0\sum_{l\ge0}\rho^l v_l R_{j\pm l}.
$$
则对 $m,n\ge0$ 有
$$
          \boxed{\quad
        \lim_{\rho\uparrow1}
          \langle R_{-m-1}^-(\rho),R_{n+1}^+(\rho)\rangle
                         =K_{mn} ,\quad}                             \tag{2}
$$
其中 $K_{mn}$ 为[反向 Hankel 矩阵](reverse.md#一个正交矩阵)。这只是交叉项的极限，未声称两个向量本身在 $\rho\uparrow1$ 时有极限。

事实上，因左、右时间支撑始终隔至少二，(2) 左侧在固定 $\rho$ 下恰为把 $R$ 换成 $Y$ 后的**负值**。设 $W(z)=\sum_{n\ge1}w_n z^n$，则
$$
       \frac{B(z)}{B(\rho z)}
              =1-\frac{W(z)-W(\rho z)}{1-W(\rho z)} .
$$
右端被扣的一项有非负系数，其系数和为一。故该比值在圆周上模至多二，且 $\rho\uparrow1$ 时几乎处处趋一。由 (1)，负向滤过的 $Y_{-m-1}$ 趋于 $\epsilon_{-m-1}^+$，正向滤过的 $Y_{n+1}$ 趋于 $\epsilon_{n+1}^-$，均为范数收敛。在[跨两个方向的配对](packet.md#按频率求和)中代入即得 (2)。

## 两个可比较的实量

对单位实列 $x=(x_0,x_1,\ldots)$，定义
$$
 \begin{aligned}
 B_+(x)&=u_0^{-2}\left\|
       \mathbb E\left[\sum_{m\ge0}x_m\Pi_{< -m}S_{-m}
                              \,\middle|\,\mathcal F_0\right]\right\|_2^2,\\
 B_-(x)&=\lim_{\rho\uparrow1}
       \left\langle\sum_{m\ge0}x_m R^-_{-m-1}(\rho),
                    \sum_{n\ge0}x_n R^+_{n+1}(\rho)\right\rangle ,
 \end{aligned}
$$
其中 $\Pi_{< j}$ 投到 $l<j$ 的增量空间，$\mathcal F_0$ 是时间零的真整层。第一式用[平面预测的极限次序](plane.md#读数)，可先按 (1) 以有限时间截断逼近投影。第二式先取有限 $x$，一般 $x$ 可在两侧同作有限截断再取限。事实上 $Y$ 滤过的算子范数不超过二，故交叉式的截断误差对 $\rho$ 一致趋零。

于是
$$
              B_+(x)=\langle x,Hx\rangle,\qquad
              B_-(x)=\langle x,Kx\rangle ,
$$
两者都在 $[0,1]$。取[几何窗](reverse.md#相同的观测面) $x_s$，只要其中一项减另一项的正部在 $s$ 上可积，就能由该文得到全格距二点定标。若正部只有次线性积分上界，则得到非高斯双向复返的纯幂样本。$B_-$ 的角得分表示不是用相互隔开的局部支撑来取得非零值。删去 $\Pi S_j$ 后 $R_j$ 依赖全时间，正是这部分的交叉项还须相对 $B_+$ 取得有号控制。
