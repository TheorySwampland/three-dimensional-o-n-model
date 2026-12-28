# 用整胞投影给全部实零点的三次势导数换基

**研究推导，待复核。** C187 取 [Ca7](../calibration/common.md#固定坐标) 中的磁漂移实零层 $S$，先假设磁三次秩 $r>0$。在 $z\in S$，$p=p_z$ 为正驻定报告，$y$ 为检测柱相对 $p$ 的增量。写 $R_z(y)=y+\mathcal F_z(y)$，$w_z(y)$ 是[检测归一的势](../extended/homolog.md#归一到固定柱)，在 $\mathscr A=\mathbb C[y]/(y)^{N+1}$ 中读，须求导的对象先多取一阶。一切矩和权按有限清单取。令
$$
   \mathcal V_z F(y)=
       \mathscr L^p(w_z(R_z^{-1}y))F(R_z^{-1}y),\qquad
   \mathcal P_z=\mathcal V_z\mathcal B,\qquad
                    \mathcal B=\sum_{e\in J_b}\tau_e .
$$
$\tau_e$ 是普通空间平移。$\mathcal P_z$ 限于内部和立方群不变部分。取一列固定的实对称有限柱 $F=(F_1,\ldots,F_r)$，在原点的实磁三次带投影 $J_{c,0}F$ 可逆。由[低层的共同左逆](../analytic/frameinverse.md#低层有共同左逆)，$J_{c,z}F$ 在近邻内有一致有界的逆。

## 结论

以 $P_z$ 表 $\mathcal P_z$ 在一附近的整簇投影。它与 $\mathscr A$ 的乘法交换。存在实矩阵多项式 $K_z(y)$，满足
$$
 \boxed{\begin{aligned}
       P_z D w_z&=(P_z F)K_z,\qquad
                    K_z(0)=(J_{c,z} F)^{-1}(J_z^x)^{-1},\\
       \mathcal P_z P_z D w_z
          &=(P_z D w_z)\,(D R_z\circ R_z^{-1}).
 \end{aligned}}                                                      \tag{1}
$$
$J_z^x$ 是[整格和的固定柱响应](../extended/transit.md#反向的一步和固定检测柱)。在缩小的实球上，$K_z$ 可作 $C^{N,1}$ 的共同 Whitney 延拓，记为 $\widetilde K$。沿任意以 $z$ 为底且 $h(z+y)=0$ 的有限弧，$h$ 为[整闭包的生成元](../transport/valuation.md)，(1) 可直接代入，每次所需阶数不超过 $N$。此时 $R_z(y)=y$，整胞作用成为普通的有限代数线性算子。

## 系数投影

对 $\mathcal P_z$ 用[整胞高矩谱尾](../extended/tempered.md#两个方向的谱尾)，按[单位置分阶圈投影](../calibration/jet.md#只在严格升次处损失范数)作同一有限级数。零次对角作用是通常的整胞算子，在第 $j$ 次张量上另乘 $D R_z(0)^{-1}$ 的代入。把余项积分圆半径选在严格小于一且大于高带衰减率处，缩球使此有限次张量仍保留严格间距。真空和全部低带各取独立小圆，在一处不分裂。对严格升次的部分至多使用 $N$ 次，每次允许目标矩和层权相应提高。由[乘法交织](../calibration/jet.md#乘标量系数不改变分簇)，各投影是 $\mathscr A$ 线性的，各像自由。特别 $P_z F$ 是近一簇的基，基和取系数的逆一致有界。这里可在固定有限的二阶目标范数取逆，实部用 $J_{c,z}$，高次逐阶消元。

说明 $P_z$ 精确消去常数及普通平移差。常数全在真空簇。按[整胞重排](../extended/tempered.md#多线性乘积的预算)，整胞作用使普通平移差仍为普通平移差，按齐次次数亦然。这里的单步等式可以先在有限柱上证明，再用任意预定的高矩和权逼近。下面给出传到圈投影的细节，避免给原函数的模设置任何统一上限。

取一个固定的低输出范数，足以使各低带的实投影连续。对任意低带投影 $P_\lambda$，$\mathcal P_z$ 的多项式可以在该输出上逼近它。确实，先作用 $n$ 次，再在全部低带的有限维和上用次数有界的多项式表示 $P_\lambda\mathcal P_z^{-n}$。按各簇的特征多项式合流插值，只除不同簇的间距。同簇用固定圆上的 $\zeta^{-n}$，系数为 $O((1+\epsilon)^n)$，$\epsilon$ 可取小于高带余量。高带遂消失。为在任意 $n$ 上沿用普通平移差的重排，只需零次整胞段的原函数有目标范数，正阶插入仍至多 $N$ 份。零次段把原函数写成至多 $b^{2n}$ 份平移后的终端预测和，按[一次估计终端尾](../extended/weak.md#一次给出整个终端)给所需的多项式层权，允许常数依赖 $n$。因此原函数只索取有限矩及权，指数尾或充分高固定权均可。这样，投影后每一齐次系数均落在普通差的闭包。由[实投影消去](../extended/weak.md#消去普通平移差)该系数的实低读数为零，对多项式尾原函数可先截断。若 $P_z$ 的像有非零首个齐次系数，其系数必在零次近一簇内，实低读数不能为零。这证得所需消去。处理空间平均的差时先对内部群投影，在整项对空间群平均，重排和闭包均按此读。

对[形式势方程](../extended/homolog.md#在势投影坐标求解)求导，按[导数同余 (3)](../analytic/change.md)在 $R_z^{-1}y$ 代入，得
$$
          \mathcal P_z D w_z
           \equiv (D w_z)(D R_z\circ R_z^{-1}).
$$
用 $P_z$ 消去同余，得 (1)。首行常数项由 $D w_z(0)=U_{c,z}(J_z^x)^{-1}$ 得出。若在有限弧上代入，按[横向识别](../sixshell/match.md#结论)有 $R_z(y)=y$，故 $R_z^{-1}y=y$。代入与算子交织，亦与圈投影交织，可逐阶用相同圆上的逆矩阵等式。

## 先把算子改读再取投影

令 $d=|z'-z|$，$\Delta=z'-z$，$I$ 为从 $p_{z'}$ 到 $p_z$ 的[带保护读取](../extended/recenter.md#两向读取)。固定较低次数 $k$ 及任意精度 $d^A$，取 $M>A+k+3$ 并可继续提高。记 $S_\Delta$ 为把 $M$ 阶多项式代入 $\Delta+y$ 后截到 $k$ 次。记 $\mathcal P_z^{[M]}$ 等为注明次数的算子。则在每份指定输出范数上
$$
     \mathcal P_{z'}^{[k]}\ \text{经 }I\text{ 后作用于 } S_\Delta
     \quad\text{满足}\quad
       I\mathcal P_{z'}^{[k]} S_\Delta
           = S_\Delta\mathcal P_z^{[M]} I + O(d^A).                  \tag{2}
$$
输入为 $p_{z'}$ 上 $M$ 次的测试，允许索取较高的固定范数。确实，[平移两份解 (2)](../extended/whitney.md#同阶差中的两个矩阵)给
$$
  R_{z'}=S_\Delta R_z-\Delta+O(d^A),\qquad
  H+I w_{z'}\equiv S_\Delta w_z+O_{\mathcal S}(d^A),
       \qquad H=w_z^{[M]}(\Delta)
$$
至 $k$ 次。第一式在常数项用[真实平移 (2)](../extended/recenter.md#用有限多项式作改读的势)，有限次逆也满足同式。第二式的普通差在后验的势槽精确消失。结合[预测改读 (3)](../extended/recenter.md#用有限多项式作改读的势)及 $\mathcal B$ 只有固定项数，得到 (2)。总次数被截掉的项至少含 $M+1-k$ 份 $\Delta$。所有展开只在指定的有限次上进行。

令 $J'$ 为相反方向读取。将 (2) 用在 $J'$ 读入的任意 $p_z$ 测试上，按 $IJ'=1+O(d^A)$，得到
$$
      I\mathcal P_{z'}^{[k]} J' S_\Delta
                       =S_\Delta\mathcal P_z^{[M]}+O(d^A).
$$
亦可先在 (2) 右乘 $(\zeta-\mathcal P_z^{[M]})^{-1}$ 的改读，左侧移项后在 $p_{z'}$ 上乘 $(\zeta-\mathcal P_{z'}^{[k]})^{-1}$。由两向读取及固定圆逆的有限矩预算，误差仍为 $O(d^A)$。积分得 $I P_{z'}^{[k]} S_\Delta=S_\Delta P_z^{[M]} I+O(d^A)$。只对常测试应用此式，则由 $\mathscr A$ 线性，这是投影**算子各系数**的平移式，故亦可直接作用于 $k$ 阶的测试乘积。

应用于 $D w_{z'}$。用高一阶的平移式，$I D w_{z'}-S_\Delta D w_z$ 逐系数是 $O_{\mathcal S}(d^A)$ 加普通差和常数。$S_\Delta P_z^{[M]}$ 的每个算子系数都消去后两项，不必把它们用 $J'$ 再读。于是
$$
   I P_{z'}^{[k]}D w_{z'}=S_\Delta(P_z^{[M]}D w_z)+O(d^A),\qquad
   I P_{z'}^{[k]}F=S_\Delta(P_z^{[M]}F)+O(d^A).
$$
第二式用 $IF=F+O(d^A)$，因 $F$ 为固定有限柱。用基的共同左逆，得 $K_{z'}=S_\Delta K_z+O(d^A)$ 至 $k$ 次。最后取 $k=N$，$A>N+1$，降回 $N$ 次在每一 $j$ 次只损 $O(d^{N+1-j})$。由[同一 Whitney 延拓](../extended/whitney.md#返回柱及延拓)得所述 $\widetilde K$。
