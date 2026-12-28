# 以两枚角流读取一圈应力的有号系数

**研究推导，待复核。** 取[常数定标](unit.md)的三维临界自由 XY 及 W。$j_i$ 为正向原格角流，$J$ 为其连续极限。采用[固定整数弦的线性泛函](length.md)，令
$$
       \Lambda_u=\sum_i u_i\Lambda_i,\quad
       j_v=\sum_j v_j j_j,\quad F_u(\xi)=\Lambda_u(\det(s_0,s_\xi)).
$$
用以下两组方向，$A=a_*(uv^t+vu^t)$。$a_*$ 是极化系数，与格距无关。

| $X$ | $A$ | $u$ | $v$ | $a_*$ |
| --- | --- | --- | --- | --- |
| $P_1-P_2$ | $A_D$ | $(e_1+e_2)/\sqrt2$ | $(e_1-e_2)/\sqrt2$ | $1$ |
| $F_{12}$ | $A_F$ | $e_1$ | $e_2$ | $1/2$ |

## 纵向单轴

任取 $r\to\infty$ 及 $y_r\in\mathbb Z^3$ 使 $y_r/r\to v$。有
$$
 \boxed{\qquad
      r^3\Lambda_u\big(X(0)j_v(y_r)\big)
              \longrightarrow\frac{3a_*}{4\pi} L_X .
       \qquad}                                                       \tag{1}
$$
这里 $a^{-3}X$ 在互离核中趋于 $-L_X T^E(A)$。若 $L_X=0$，则左侧为 $O(r^{-\eta})$，某个 $\eta>0$。因此可用左侧乘 $r^\eta$ 的上极限为正无穷检验严格正号。式 (1) 不使用[两流一应力](joint.md#两枚流和一枚应力)的额外三点系数 $\lambda$，也无须预先知道 $C_J$。

读 $\Lambda_u$ 时可取另一枚真流，允许任意整数 $R$ 满足 $R/r\to\infty$。以 $j^\circ$ 记前后键的居中平均。将 (1) 中的 $\Lambda_u$ 换成
$$
       \frac{R^4}{2C_{J,R}}\sum_{\sigma=\pm1}
              E\big[j_u^\circ(\sigma R e_3)\,(\ \cdot\ )\big] ,
       \qquad C_{J,R}=-R^4 E[j_1(0)j_1(Re_1)] ,
$$
仍有同一极限和零系数时的余幂。

## 球面上的远端

写 $F(A,n,w,u)$ 为[三点标准图 (3)](joint.md#两枚流和一枚应力)中 $T^E(A,n),J(w,0),J(u,\infty)$ 的配对。对单位 $n$，$x/r\to n$ 时有
$$
   r^3 \Lambda_u\big(X(0)j_w(x)\big)
                \longrightarrow -\frac{L_X}{C_J}F(A,n,w,u) .       \tag{2}
$$
对方向一致，$w$ 为实向量。

证明时令 $Y=X(0)j_w(x)$。在 $s=\lceil 32r\rceil$ 有 $m_s(Y)\le C_w r^{-5}$，由两只互离小盒中的[三次、二次预测](splitting.md#从居中反演奇部回到一条有向弦)及[同一续接估计](../xy-cft/screen/period.md)，大盒外测取预测的符号。若 $L_X=0$，由[应力消元](unit.md#对相对误差求和)多付 $r^{-\eta}$。由[流投影 (5)–(6)](length.md#单分量的有号泛函)有 $|\Lambda_i(Y)|\le C_w r^{-3}$，并且当 $i=1,2$ 且 $R/s$ 足够大时，
$$
 \left|\frac{R^4}{2}\sum_{\sigma=\pm1}
             E[j_i^\circ(\sigma R e_3)Y]
    -R^4 E[j_i^\circ(0)j_i^\circ(R e_3)]\,\Lambda_i(Y)\right|
        \le C_w(r/R)^\eta r^{-3}.
$$
这里可减小 $\eta$。两个方向的平均已把 $Y$ 精确投到 $\Pi_iP_{\det}$，余项在 $R/32$ 处用[一致余幂 (5)](length.md#单分量的有号泛函)及两盒切口。零系数时右边同样可多付 $r^{-\eta}$。由 S19，第二项的校准因子与 $C_{J,R}$ 均趋于 $C_J>0$，故同时取 $R/r\to\infty$ 的替换合法。

在该估计中先取 $R=\lfloor Kr\rfloor$，再由[联合分离核](joint.md#同一次原格取限)送 $r\to\infty$。随后 $K\to\infty$，外流趋于无穷远的初级插入，因为 $u\perp e_3$，其反演矩阵仍固定 $u$。中间流移到原点后应力在 $-n$，三点式对 $n$ 反号不变。余项乘 $r^3$ 后至多 $C_w K^{-\eta}$，这就给出 (2)。

将 $w=n$ 代入，上述三点式化为
$$
      -F(A,n,n,u)
        =4\lambda (n^t A n)(n\cdot u)
                            +\frac{3C_J}{4\pi}n^t A u .             \tag{3}
$$
取 $n=v$，第一项消失而第二项给 $3C_J a_*/(4\pi)$，故有 (1)。

## 接触项与一个带号和

在全格写 $X(0)=\sum_e c_e\cos(\theta_{b_e}-\theta_{a_e})$，每条弦 $e$ 固定一个方向，置 $\xi_e=b_e-a_e$。对任一紧支格点实函数 $f$ 记 $\partial_j f(x)=f(x+e_j)-f(x)$。将[格点角变分](../ising-iii/current.md#单流与全部磁阶的共同极限)用于 $X$ 乘一枚远端键，后者在 $f$ 的支撑以外。按[双向读法 (6)](length.md#去掉远端的居中)取远端极限，得
$$
     \sum_{x,j}\partial_j f(x)\Lambda_u(Xj_j(x))
            =-\sum_e c_e F_u(\xi_e)(f(b_e)-f(a_e)).                 \tag{4}
$$
右边使用 $\Lambda_u$ 的平移不变性。若 $f$ 在模板处等于 $v\cdot x$，其负号后的和为
$$
  D_X=\sum_e c_e (v\cdot\xi_e)F_u(\xi_e)
       =
       \begin{cases}
           1/\beta_\chi,&P_1-P_2,\\
           2F_1(e_1+e_2),&F_{12}.
       \end{cases}                                                  \tag{5}
$$
两者都严格为正。第一项用两条轴的方向系数及 $F_i(e_i)=1/\beta_\chi$，第二项用四个入射面的平移不变性、方向反号及[严格增量 (2)](length.md#结论)。

可在同一读数中去掉 (3) 的 $\lambda$。在 $Q_4$ 内令 $\psi(x)=v\cdot x$，在其外令
$$
        \psi(x)=|x| f(\widehat x\cdot v),\qquad
                f(t)=\tfrac{35}6\left(t^3-\tfrac37 t\right).
$$
则有
$$
 \boxed{\qquad
       a_* L_X
          =D_X+\lim_{M\to\infty}
              \sum_{|x|\le M}\sum_j
                     \partial_j\psi(x)\Lambda_u(X j_j(x)).
       \qquad}                                                      \tag{6}
$$
这是按球截断的和，不要求绝对收敛。

取半径 $M$ 球的指示 $\chi_M$，在 (4) 用 $\chi_M\psi$，格差写成 $\chi_M\partial_j\psi+\psi(x+e_j)\partial_j\chi_M$。第一项是 (6) 的有限和。对第二项带上负号后沿每一坐标直线分别取两端出入球的键。每方向只有 $O(M^2)$ 枚，每项是 $O(M^{-2})$。由 (2) 在球面邻域的一致极限，切向格点 Riemann 和给
$$
       -\frac{L_X}{C_J}\int_{S^2}
                          f(n\cdot v) F(A,n,n,u)\,dS(n).
$$
投影面积元为 $|n_j|\,dS$，直线两端符号相反，正好恢复法向 $n_j$。投影盘边缘可先删固定小条带，所删键数比例随带宽消失。由于 $n^t A n=2a_*(n\cdot u)(n\cdot v)$，写 $t=n\cdot v$，球面概率下
$$
       E[t f(t)]=1/3,\qquad E[t(1-t^2) f(t)]=0,\qquad
                 E[(n\cdot u)^2\mid t]=(1-t^2)/2 .
$$
代入 (3)，积分连同前因子恰为 $a_*L_X$。由 (4) 证得 (6)。该恒等式把真正的严格正接触与其余各处的响应分开。余和仍需严格大于 $-D_X$，接触本身的正号尚不够。
