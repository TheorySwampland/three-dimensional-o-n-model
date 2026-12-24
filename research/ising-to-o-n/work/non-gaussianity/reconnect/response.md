# 一枚远磁腿与内区谐波的位势公式

**研究推导，待复核。** 用[任意倍率横向磁场](degree.md)的三维最近邻球面模型、周期磁化率端点 $\beta_*$、W、固定 $N\ge3$ 及 $p$ 时间纪录 $L\ll R$。记 $g=g_L$，$w=v_R(f)$ 为远环带的光滑非负窗。用 $\mathbf S=\sqrt2\,s$，$\Phi_i=\mathbf S_i/\sqrt g$，$\mathbf B=\sqrt g\,\mathbf S_w$。对固定光滑紧支向量窗 $H$，写
$$
        M(H)=L^{-3}\sum_i H(i/L)\cdot\Phi_i,\qquad
           \langle F\rangle_H=\frac{\langle F e^{M(H)}\rangle}
                                      {\langle e^{M(H)}\rangle},\quad
         m_H=G*H,\quad h_H=\int H .
$$
所有内积为双线性，先取偶周期热力学极限。这里不假定 $\mathbf B$ 的二阶范数有界。

## 结论

取两两互离的内位置 $i_j/L\to x_j$，正整数 $k_j$，非零复零向量 $v_j$，固定向量 $\omega$，
$$
                   A=\prod_j(v_j\cdot\Phi_{i_j})^{k_j}.
$$
对给定的有限维磁窗族，可再取共同子列，得到
$$
 \boxed{\quad
      \langle(\omega\cdot\mathbf B) A\rangle_H
          -(\omega\cdot h_H)\langle A\rangle_H
         \longrightarrow
           \sum_{0\le a_j\le k_j}
                c_{\mathbf a}(\omega;\mathbf v)
                    \prod_j (v_j\cdot m_H(x_j))^{a_j}.
       \quad}                                                       \tag{1}
$$
在 (1) 中先取张成空间维数至多 $N-1$ 的实颜色方向，再允许这些方向上的任意复窗。左边去掉远腿时即[内谐波位势公式](../paint/shift.md)。各系数对 $\omega$ 线性，对 $v_j$ 齐次 $k_j-a_j$ 次，在非零零锥上全纯，次数为零时与此 $v_j$ 无关。它们在同时正交旋转下不变，且不依赖所选超平面。

单内点 $x$ 时，不用子列选择就已能识别系数。令 $v^2=0$，$k\ge1$，则
$$
  \boxed{\quad
      \lim\left(\langle(\omega\cdot\mathbf B)
                                    (v\cdot\Phi_i)^k\rangle_H
       - (\omega\cdot h_H)\langle(v\cdot\Phi_i)^k\rangle_H\right)
              = k C_k(\omega\cdot v)
                          (v\cdot m_H(x))^{k-1}.
       \quad}                                                       \tag{2}
$$
这里 $C_k$ 为[归一同根系数](return.md#结论)，$\Phi$ 的 $\sqrt2$ 已计入。以下不必令 $R g_R/(L g_L)$ 有正下界。

## 一枚远腿和一枚内点的所有实配对

给任意 $i/L\to x$。先证明
$$
 \begin{aligned}
         \langle\mathbf B\rangle_H &\longrightarrow h_H ,\\
       \langle(\omega\cdot\mathbf B)(v\cdot\Phi_i)\rangle_H
              &\longrightarrow \omega\cdot v+
                                 (\omega\cdot h_H)(v\cdot m_H(x)).
 \end{aligned}                                                       \tag{3}
$$
(3) 对全部颜色的光滑磁场成立。按[共同纵轴的次数](degree.md#共同轴的次数)，第一个聚点为一次，第二个至多二次。确实只有一枚远腿，固定标签总数为一或二。给每根标签取同一纵轴的复零方向，两个位置互离且普通磁窗与各点的响应有界。再作线性组合得到所需颜色。一次项和常数项由两点及 $G_{\rm lat}(i,w)\to1$ 确定。

只剩两枚磁窗 $a,b$ 的二次项。先令它们实且非负，使用格点权 $[a]_L,[b]_L$。用同一字母 $I=\delta_i/\sqrt g$、$W=\sqrt g\,w$ 表位置权。记 $P_0,P_1,P_2$ 为实配对 $(IW)(ab),(Ia)(Wb),(Ib)(Wa)$ 的权，每条按 $\sqrt2$ 实腿计费。$P_0$ 是单桥 $I\to W$ 的余图二点，由[单臂横色响应](degree.md#光滑横场)趋于 $G(a,b)$。该证明将根放在 $i$ 同样适用，平移远窗只付 $O(L/R)$，允许在余图上整体转动磁轴。

取平面复色 $z=s^1+\mathrm i s^2$。对两枚固定的非负权 $I,a$，由[两个交叉配对 (1)](../../continuity/cut.md#两个交叉配对)，
$$
       D(v,t)=
         G_{\rm lat}(I,v)G_{\rm lat}(a,t)
          +G_{\rm lat}(I,t)G_{\rm lat}(a,v)
                      -\langle z_I z_a\bar z_v\bar z_t\rangle
$$
为正半定型。$D(W,W)=O(1)$ 由去掉非负末项，$D(b,b)\to0$ 由普通磁窗与点槽的 Wick 极限。因此 $D(W,b)\to0$。其最后一项恰为 $P_0+P_2$。交换 $a,b$ 得 $P_0+P_1$。故每份配对均取相应普通二点乘积的极限。对带号窗线性延拓，得到 (3)。此处只使用**固定**正权 $I,a$ 的矩阵正性。

## 从正实部比去掉远腿的直接项

先固定一个实单位轴 $e$，令
$$
       v_j=e+\mathrm i u_j,\qquad \omega=e+\mathrm i u_0 ,
                  \qquad u_j\perp e,\quad |u_j|=1 ,
$$
各 $u_j$ 都实。取 $J=\sum_j\lambda_j v_j\cdot\Phi_{i_j}$，$\lambda_j\ge0$，只考虑实磁窗 $H$ 在 $P=e^\perp$ 中取值。写
$$
       p(s)=\langle e^{sJ}\rangle_H,\qquad
       b(s)=\frac{\langle(\omega\cdot\mathbf B)e^{sJ}\rangle_H}{p(s)} .
$$
由[实锥管](../../continuity/cone-source.md#实铁磁图)，$p$ 在 $\Re s>0$ 无零点，$b$ 在其中有非负实部。对后者先加一枚远腿变量，沿相应锥方向用逼近多项式的对数导数，再代零。边界情形先加小正纵源。且
$$
                  b(-\bar s)=-\overline{b(s)},
$$
由只翻转 $e$ 轴。若 $p$ 在 $|s|\le r$ 无零，$b(s)=\sum b_n s^n$，则
$$
                   |b_n|r^n\le n b_1 r\qquad(n\ge1).                \tag{4}
$$
确实 $b_n$ 奇数次为实，偶数次为纯虚。令 $u(\theta)=\Re b(r e^{\mathrm i\theta})$，则 $u(\theta)\cos\theta\ge0$。在 Fourier 公式中，奇数 $n$ 用 $|\cos n\theta|\le n|\cos\theta|$，偶数 $n$ 用 $|\sin n\theta|\le n|\cos\theta|$，积分右边正是 $n\pi b_1r$。这只用近零圆盘，并没有假设远腿的平方有统一界。

给实单位向量 $a\in P$ 和实光滑窗 $l$，使
$$
                     (v_j\cdot a)(G l)(x_j)=0\qquad(\forall j).
$$
将 $H$ 换成 $H+t a l$，$t$ 在实轴上任取固定值。由[内谐波的前两阶 (5)](../paint/shift.md#消去一个实磁方向)，$p'(0),p''(0)$ 的极限与 $t$ 无关。由[同文的整函数估计 (3)](../paint/shift.md#只用前两个导数控制全部高阶导数)，可以选与 $t$ 无关的 $r>0$，使每个固定 $t$ 在充分大的图上皆有 $|p(s)-1|\le1/2$ 于 $|s|\le r$。先取格距极限再改变 $t$ 即可，不要求开始可用的图大小对 $t$ 一致。又由 (3)
$$
                b_1=\operatorname{Cov}_{H+t a l}(\omega\cdot\mathbf B,J)
                   \longrightarrow \sum_j\lambda_j\,\omega\cdot v_j .
$$
由 (4)，$p(s)(b(s)-b(0))$ 的各个固定阶系数的上极限对 $t$ 有统一界。按 $\lambda_j$ 的有限组正值插值，得到 (1) 左侧对 $t$ 的同一控制，其中 $b(0)$ 的极限是 $\omega\cdot h_{H+t a l}$。由[共同轴次数](degree.md#共同轴的次数)，该左侧有总次数至多 $1+\sum k_j$ 的多项式极限。固定标签数任意，但远腿只放一枚，全部二点上界仍成立，故可取有限表的共同聚点。实多项式有界只能为常数，因而此极限消去了 $t$。

## 在超平面内分离各槽

当所有 $(G l)(x_j)=0$ 时，上述消去对一切共同轴方向成立。固定 $e$，这些方向的谐波幂张成所有复零方向的相应幂，见[内谐波的张成性](../paint/shift.md#取限及次数)。因此对任意标签，(1) 左侧只读 $m_H(x_j)\in P_{\mathbb C}$ 的向量表。取各点附近的一组小窗即可独立指定这些位势，因为 $G$ 在零点发散而在分离处有界。取限时可先补入这组插值窗。

在一处 $x_j$ 取 $(G l)(x_i)=\mathbf1_{\{i=j\}}$。要对任意实单位 $a\in P$、满足 $v_j\cdot a=0$ 的复零方向得到导数为零，可在 $a^\perp$ 内用共同轴 $e$ 的这些 $v_j$ 作张成，因 $e\perp a$。维数恰为二时用两个零方向即可。其它各槽可任意张成。因此对给定标签和磁窗族，这一消去是被测方向及各零向量上的多项式恒等式。固定 $a$ 的一个实单位初值，将 $a,v_j$ 同时在 $P$ 内作实正交旋转，$P^\perp$ 上恒等。对每个这样的 $a$ 恒等式在全部磁位势和其它标签上仍成立。对旋转参数作复解析延拓，就得到任意复单位 $a\in P_{\mathbb C}$ 以及与其正交的任意 $v_j$ 的同一消去。可用非各向同性向量生成的反射 $I-2zz^{\mathsf T}/(z\cdot z)$ 作有理延拓。

对一般 $v_j$，其投影到 $P_{\mathbb C}$ 非零，且在 $v_j\cdot e\ne0$ 时投影的双线性平方为 $-(v_j\cdot e)^2\ne0$。因此投影的正交补在 $P_{\mathbb C}$ 内由复单位向量张成，维数一时也成立。得到只依赖一个标量 $v_j\cdot m_H(x_j)$。在 $v_j\cdot e=0$ 时仍可延拓，因为非零复零向量不可能平行实法向 $e$，可在固定小邻域用某个 $P$ 内向量与 $v_j$ 的非零内积恢复各系数。这同时给出零锥上的全纯性。按[局部次数的证明](../paint/shift.md#局部次数与两个位置)，负齐次次数的系数为零，零次的为常数。

对两个超平面 $P,P'$，其交至少一维。给定有限表的共同极限并在共同非零方向上插值，对各 $v_j$ 与该方向内积皆非零的情形，两份标量系数完全相同。由连续性在全部标签上相同。允许先加入有限多个所需的比较超平面，或对可数稠密的旋转及其共同方向先取共同子列。于是系数对超平面选择无关，由真实自旋的内部旋转不变性取得同时正交不变性。上述论证只需在固定有限维窗族及其插值窗中取限，并可对任一给定有限或可数批测试一并进行。

## 一处谐波

系数对 $\omega$ 线性，且同时正交不变。一处非零零向量 $v$ 的稳定子的不动向量只在 $\mathbb C v$ 内。具体可对反射作上述复延拓，任何与 $v$ 正交且双线性平方非零的向量都给一个固定 $v$ 的反射；这些向量张成 $v^\perp$，因 $N\ge3$。故每个系数必为 $\omega\cdot v$ 乘与 $v$ 无关的常数，后者用复正交群在非零零锥的传递性。齐次性只允许 $a=k-1$。

取 $v=(e_1+\mathrm i e_2)/\sqrt2$、$\omega=\bar v$ 和 $H=t\bar v\,l$，其中 $l$ 为非负光滑内窗。直接项 $\omega\cdot h_H=0$。平面总荷只留 $t^{k-1}$，由[同根系数](return.md#结论)及平移远窗，系数极限为 $k C_k(G l)(x)^{k-1}$。这就是 (2)。位势公式没有自动确定多处谐波之间的低磁阶系数。
