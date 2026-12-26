# 压低两份场之差时的条件方差

**高斯引理，研究推导待复核。** 在有界开盒 $K$ 上，设 $L=(X,Y)$ 为两套独立同律的实高斯分布场，满足[重叠恢复](square.md)的条件。取实随机变量 $E$ 有各阶矩，满足下列混合累积量消失。这里 $L_1,\ldots,L_m$ 是盒内任意实线性磁窗，
$$
  \kappa(E,L_1,\ldots,L_m)=
  \kappa(E,E,L_1,\ldots,L_m)=0\qquad(m\ge3).                        \tag{1}
$$
另假定 $\kappa(E,L_1)=0$。设 $A$ 是这些磁窗生成的第二高斯混沌空间的元素，即中心化二次磁窗多项式的 $L^2$ 闭包。撇号表示整体的独立副本。若对两种局部重叠 $X X',Y Y'$ 的任意非负可测权 $W$ 有
$$
      \mathbb E W(E-E')^2\le C\,\mathbb E W(A-A')^2 ,                \tag{2}
$$
则 $E-\mathbb E E$ 也属于同一第二高斯混沌空间。足够在盒内测重叠。

## 由两个累积量得到二次式

每一分量在 $L^2(K)$ 上的协方差算子是正的 Hilbert–Schmidt 算子。取正特征值 $s_j$ 及实标准正交特征函数，把两分量的指标合列，仍记特征值为 $s_j$，将相应读数除以 $\sqrt{s_j}$ 得一列独立标准高斯 $\xi_j$。有零特征值时略去。光滑逼近使 (1) 适用于这些读数，所生成的信息就是盒内磁场的完备化。

令 $Z=(\xi_1,\ldots,\xi_n)$，$m_n=\mathbb E(E\mid Z)$，$v_n=\operatorname{Var}(E\mid Z)$。则
$$
          m_n=\mathbb E E+\text{中心化二次式},\qquad
          v_n=a_n+b_n^{\mathsf T} Z+Z^{\mathsf T}B_n Z ,
                   \qquad a_n\ge0,\ B_n\succeq0 .                 \tag{3}
$$
事实上对 $e^{h\cdot Z-|h|^2/2}$ 的倾斜，$E$ 的均值和方差都是 $h$ 的至多二次多项式。这两个函数在零点的高次系数由 (1) 消去，均值的一次项也消失。解析性只需对 $Z$ 倾斜，用 $E$ 的矩和高斯指数矩即可。由 Hermite 展开得 $m_n$ 的断言。在倾斜后 $Z$ 只平移，故 $m_n$ 的方差也至多二次。用全方差公式相减，得到 $v_n$ 的倾斜期望至多二次。再用 Hermite 展开，$v_n$ 是二次以下的非负多项式，高斯律满支撑给出 (3)。

## 任意强度的差场权

记 $L_\pm=(L\pm L')/\sqrt2$，标准坐标为 $\xi_j^\pm$。取 $t>0$，用
$$
 W_t=\frac{\exp\{-\frac t2\sum_j s_j((\xi_j^-)^2-1)\}}
              {\mathbb E\exp\{-\frac t2\sum_j s_j((\xi_j^-)^2-1)\}} .
$$
指数中的和是差场两分量的 Wick 平方在盒内的积分。可以光滑逼近盒的指示函数，按 $c^2$ 可积取二阶极限，或直接用协方差算子的谱截断，二者给出同一积分。详言之，任意有界乘子 $w$ 的 Wick 二次读数对应核 $C^{1/2}wC^{1/2}$，这里 $C$ 是盒上的协方差算子，核的 Hilbert–Schmidt 范数平方为 $\iint w(x)w(y)c(x-y)^2\,dx\,dy$，求和时计两个分量。这可先对有限秩核用正交展开，再作 Hilbert–Schmidt 逼近。根据[重叠恢复](square.md)，$W_t$ 是允许的权。

由 $\sum_j s_j^2<\infty$，每个有限 $t$ 的这个权属于所有有限 $L^p$。确实逐项积分时，未归一化权的 $p$ 次矩的对数为 $\frac12\sum_j (pt s_j-\log(1+pt s_j))$。由有限截断和一致可积性，在 $\mathbb E_t=\mathbb E W_t$ 下，正模式与负模式仍独立，各自坐标独立，方差分别为一和 $(1+t s_j)^{-1}$。

把 $A$ 写成实对称平方可和矩阵 $Q$ 给出的中心化二次式，则
$$
 A-A'=2\sum_{i,j}Q_{ij}\xi_i^+\xi_j^-,
 \qquad
 \mathbb E_t(A-A')^2=4\sum_{i,j}\frac{Q_{ij}^2}{1+t s_j}\to0          \tag{4}
$$
当 $t\to\infty$。这里的二次式截断在未倾斜律中有四阶收敛，可由高斯配对直接得到，故能在每个固定 $t$ 下先取完截断极限。

## 保留至少一半

第一份原场的标准坐标在此权下均值为零，协方差至少为 $I/2$。由 (3)，
$$
                 \mathbb E_t v_n\ \ge\ \tfrac12\mathbb E v_n.
$$
令 $n\to\infty$。条件矩按鞅收敛，$E$ 的四阶矩保证 $v_n\to v=\operatorname{Var}(E\mid L)$ 于 $L^2$，故 $\mathbb E_t v\ge \mathbb E v/2$。给定两份磁场，$E,E'$ 仍条件独立，因倾斜只读磁场。于是
$$
         \mathbb E_t(E-E')^2\ge 2\mathbb E_t v\ge \mathbb E v.
$$
结合 (2)、(4) 得 $v=0$。再由 $m_n$ 的形式和二阶鞅收敛便得到结论。这里不需要假设 $E$ 的独立残差本身是高斯。
