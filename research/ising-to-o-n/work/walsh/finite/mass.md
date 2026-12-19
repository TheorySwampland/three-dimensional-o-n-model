# 热迹和固定端的两片访问

下面把周期奇绕圈与固定端贯穿开路的数目问题，分别缩至两片归一化访问量很小的线路。用同一正场圆周自旋展开同时处理。所缺的是这些较轻线路的几何估计。

## 二次谐波

用[对齐开路](mark.md#对齐开路与双标记)的有限图实配对，外场均沿 $e_1$，可分成多个标签。写 $\mathcal L$ 为闭圈和开放路径的全体，$\mathcal P$ 为开放路径。若格点 $x$ 的半度是 $k_x$，线路 $\ell$ 在该点的配对段数为 $v_x(\ell)$，定义
$$
 a_x(\ell)=\frac{v_x(\ell)}{k_x+1},\qquad
 V_A(\ell)=\sum_{x\in A}a_x(\ell).
$$
令 $Q_x=\cos(2\theta_x)$、$R_x=\sin(2\theta_x)$。则
$$
 \langle Q_x\rangle=\mathbb E\sum_{\ell\in\mathcal P} a_x(\ell),
 \qquad
 \langle R_x R_y\rangle
 =\mathbb E\sum_{\ell\in\mathcal L}a_x(\ell)a_y(\ell)\quad (x\ne y).
                                                                    \tag{1}
$$
后式在零场是[圆周配对的二荷核](../../os/plane.md)的异点版本。

为证明带场结论，插入 $s_x^{\mathsf T}D s_x$，其中 $D$ 依次取 $\operatorname{diag}(1,-1)$ 和交换两个坐标的矩阵。两者都对称无迹。新增两条半边不能相互配对，否则迹为零。把它们消去，相当于任选原来的一对半边，在该处插入矩阵 $D$。两个次序的和乘局部系数之比 $1/[2(k_x+1)]$，得到每一段的权 $1/(k_x+1)$。一个对角插入只在开放路径给非零值，一条路上的两个交换插入给单位矩阵，两个不同线路上的单个交换插入均为零。这证明 (1)。同一点两次插入要另计接触项。

固定两个不交集合 $A,B$，置
$$
 D_{AB}=\sum_{x\in A,\ y\in B}\langle R_x R_y\rangle .
$$
则
$$
 \boxed{\quad
 \mathbb E\sum_{\ell\in\mathcal L}V_A(\ell)V_B(\ell)=D_{AB}
 \le 4\sum_{x\in A,\ y\in B}(C_{xy}+m_xm_y)K_{xy}.
 \quad}                                                          \tag{2}
$$
右端 $C,K$ 分别是纵向中心化与横向二点核，$m$ 是纵向磁化。最后一步用幅度格条件，给定幅度后 $\langle X_xX_y\rangle$ 与 $\langle Y_xY_y\rangle$ 对横向幅度分别不增和不减，且两组符号独立。零场下还有
$$
 D_{AB}=\tfrac12\sum_{x\in A,\ y\in B}
 \langle\cos(2\theta_x-2\theta_y)\rangle
 \le\tfrac12\sum_{x\in A,\ y\in B}G_{xy}^2
$$
其中 $G$ 是该图的点积二点，使用[二端绕数比较](../../os/terminal.md)。

## 两种几何

* 周期立方体取两片相距正比例的时间带，令 $\mathcal B$ 是沿时间方向奇绕的闭圈。
* [标准固定端柱体](../../os/vector/twist.md#把三维环带压到一个标准柱体)在中间取两片相距正比例的时间带，令 $\mathcal B$ 是连接两个固定标签的开放路径。

两种情形每条 $\ell\in\mathcal B$ 都访问两片。记 $N=|\mathcal B|$。各尺度可分别选择任意这样的片。若 $D_{AB}=0$，由 (2) 有 $N=0$ 几乎处处。否则对 $\epsilon>0$，令
$$
 N_{\rm small}(\epsilon)=
 \#\{\ell\in\mathcal B:V_A(\ell)V_B(\ell)<\epsilon D_{AB}\}.
$$
其余线路期望数至多 $1/\epsilon$。特别对 $L>0$，
$$
 \Pr\{N\le m+L\}
 \ge\Pr\{N_{\rm small}(\epsilon)\le m\}-\frac1{\epsilon L}.         \tag{3}
$$
因此在两种几何中，存在常数 $\epsilon,\delta>0$ 和 $m<\infty$ 使
$$
 \inf_{\rm scale}\Pr\{N_{\rm small}(\epsilon)\le m\}\ge\delta        \tag{4}
$$
分别与立方热迹、固定端扭转的一致有界等价。确实，在周期情形用[奇绕圈稀释](route/thinning.md)的固定分位判据和[热迹等价定理](../../ising-ii/winding.md)；在固定端情形，$N$ 是[独立 Bernoulli 和的分布极限](../../lee/phase/angle.md)，其均值为 $T$，方差至多为 $T$，故有统一的有限分位数当且仅当均值一致有界。再用 (3) 及 $N_{\rm small}\le N$。

## 一条按两片访问量抽样的线路

还有一个等价的单线路判据，使用**实际**的 $D_{AB}$，不能随意缩小。若 $D_{AB}>0$，以每个样本中的每条线路给出权 $V_A(\ell)V_B(\ell)/D_{AB}$，对总体平均后正好是概率。由此律记为 $\mathbb E_* $，则
$$
 \mathbb E N=\mathbb E_*
 \left[\mathbf1_{\ell\in\mathcal B}\frac{D_{AB}}{V_A(\ell)V_B(\ell)}\right].
$$
因此正场二次谐波控制的是线路的加权分布。仅在该抽样律下有正概率见到一条两片访问量大的线路，仍不足以给出所需负矩。式 (4) 允许极少数构形存在任意多轻线路。反过来，若沿一列热迹或曲率趋于无穷，则每个固定 $\epsilon>0$ 都有 $N_{\rm small}(\epsilon)$ 沿该列依概率趋于无穷。
