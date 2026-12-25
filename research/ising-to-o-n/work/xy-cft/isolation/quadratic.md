# 二阶尺度步由对数响应定出

**条件定理，研究推导待复核。** 取[有限维步长](reduction.md)的报告方程和[对数响应](resonance.md)的共形基场。以下把 [Huang 更正版第 39–42 章](https://hexagonmath.org/2612.02399v2)中测试转移、逐格分配和真实响应的作用限定到一阶恒等式。若二次项足以检测实际步，即可直接构造三次多项式给访问长度。未从 XY 建立下列报告输入。

## 两种转移

报告的正向方程写作 $s_{n+l}=T(s_n)+O(\rho_0^n)$，$s\in X$，基点置零，$L=DT(0)$。其余方程和记号沿用[一次矩及有限维余项](reduction.md#常列方程和一次矩)，$x\in\mathbb R^r$，$U:\mathbb R^r\to X\oplus Y$ 为常列空间的坐标嵌入，$h_u=(Uu)_s$ 满足 $Lh_u=h_u$。取 $b>1$ 为此 $l$ 步的总倍率，$\rho=b^{-3}$。

另有作用在测试空间 $\mathcal B$ 上的一步转移 $K_s$，记 $K=K_0$。用 $\mathcal E$ 表示维数三、全立方及内部 $O(2)$ 不变的态空间。设有有界线性映射
$$
 a:\mathcal B\to\mathcal E,\qquad j:\mathcal E\to\mathcal B,\qquad
 aj=1,\quad aK=\rho a,\quad Kj=\rho j .
$$
对每个 $u$ 仅在 $s=\epsilon h_u$ 的一阶取以下恒等式，记 $\dot K=DK_0[h_u]$。设 $a_\epsilon=a+\epsilon\dot a$，$R_\epsilon=\rho I+\epsilon\dot R$ 使
$$
        a_\epsilon K_{\epsilon h_u}=R_\epsilon a_\epsilon+o(\epsilon),
        \qquad \dot R=a\dot K j .                                    \tag{1}
$$
第二式由第一式右乘 $j$ 得到。若 $K_s$ 在一阶保持上述对称，且对称子空间的 $\rho$ 谱簇在基点孤立、半单，投影恰为 $ja$，则可取该簇的 Riesz 投影延拓来给出 (1)。也可直接在 $\ker a$ 上解
$\dot a(\rho-K)=a\dot K$，在 $\operatorname{im}j$ 上置零，此时先投影到对称子空间。

## 分配恒等式

取一个固定线性嵌入或读数 $V:X\to\mathcal B$，记 $W=aV$。设对称中性方向的物理响应为
$$
                         A_u=W h_u\in\mathcal E,
$$
且 $u\mapsto A_u$ 单射。如[维数三标量插入](insertion.md)，这是从常列变分取得的参照二点扣除响应。若常列由实际磁矩变分分离，则响应表示已使该映射单射。设在零点及沿 $h_u$ 的一阶有
$$
   VDT(s)h
     =\mathcal D\left(\sum_{i\in I}K_s\tau_i Vh+\chi_s(h) H_s\right),
                         \qquad |I|=b^3 ,                            \tag{2}
$$
其中 $\tau_i$ 表平移，$\chi_s$ 为线性泛函。$\mathcal D$ 将局部读数的各点贡献平移回格点原点再求和。只需下列一阶消去式
$$
   a_\epsilon\tau_i=a_\epsilon,\qquad
   a_\epsilon\mathcal D=a_\epsilon,\qquad
   K_{T(\epsilon h_u)} H_{\epsilon h_u}=o(\epsilon) .                 \tag{3}
$$
前两式只需在所涉及的读数空间成立。若 $\mathcal D h=\sum_i\tau_{-i}V_i h$ 且 $\sum_i V_i h$ 与 $h$ 只差常数，第二式由第一式和 $a_\epsilon 1=0$ 得到。无限求和须在相应范数收敛，亦可先在稠密局部测试上取式再连续延拓。

记 $W_\epsilon=a_\epsilon V$。因 $T(\epsilon h_u)=\epsilon h_u+o(\epsilon)$，由 (1)、(3) 及 $\rho>0$，有 $a_\epsilon H_{\epsilon h_u}=o(\epsilon)$。故对 (2) 用 $a_\epsilon$ 得
$$
          W_\epsilon DT(\epsilon h_u)
                     =b^3 R_\epsilon W_\epsilon+o(\epsilon).
$$
零阶给 $WL=W$。在一阶右乘 $h_v$，两份 $\dot W h_v$ 恰好抵消，得到
$$
            W D^2T(0)[h_u,h_v]=b^3 a\dot K j A_v .                    \tag{4}
$$
这里不需 $a_\epsilon$ 在高阶或在真实漂移的所有邻近点保持平移。

## 从两个磁多项式识别测试转移的微分

取 $B=A_v$、$C=A_w$。对[磁模板](resonance.md#测量及结论)要求有 $q_B\in\mathcal B$ 与 $p_C\in\mathcal B^*$，满足
$$
       \rho^{-n}K^n q_B\to jB,\qquad
       \rho^{-n}p_C K^n\to\langle C,a(\,\cdot\,)\rangle
                                                                    \tag{5}
$$
于相应范数。在测试转移的谱按物理能带分解且两端已滤去低谱时，这正是首项。只对每个固定的大 $n$ 比较一次线性响应。用 $\mathcal R_{A_u}$ 表[伸缩单位也微分的式 (1)](resonance.md#测量及结论)，要求
$$
      \mathcal R_{A_u}(b^{-n};B,C)
        =\partial_\epsilon\big[
            p_{C,\epsilon}K_{\epsilon h_u}^{\,n}q_{B,\epsilon}
                          \big]_{\epsilon=0}+o(n\rho^n),             \tag{6}
$$
其中两端随参数在零可微。若固定偏移的物理恒等式可逐一微分，采用相同的一阶输入 $h_u$，则只需逐 $n$ 使用所得精确等式，最后才送 $n\to\infty$。某一格点误差对每个 $n$ 都趋零，尚不意味着它除以变分尺度后也趋零。

由 (5)，端点微分的费用为 $O(\rho^n)$。乘积微分的中间部分除以 $n\rho^n$ 为
$$
      \frac1{\rho n}\sum_{k=0}^{n-1}
             (\rho^{-k}p_C K^k)\,\dot K\,
             (\rho^{-(n-1-k)}K^{n-1-k}q_B) .
$$
两端序列有界且收敛，先去固定长度的两头，再送该长度至无穷，即得极限 $b^3\langle C,a\dot K j B\rangle$。据[对数响应主项 (2)](resonance.md#测量及结论)及 (4)，
$$
    \boxed{\quad
          \langle A_w,W D^2T(0)[h_u,h_v]\rangle
                  =4\pi\log b\, \mathcal C(A_u,A_v,A_w).
          \quad}                                                    \tag{7}
$$
右端对三个参数完全对称。这是标量系数比较，不要求在变分族上微分谱隙。

## 二次项的可检验结论

取完整固定方程 $F$、截面 $a^\circ(x)$ 及 $G(x)=F(a^\circ(x))$ 如[有限维步长](reduction.md#一个有限维余项)。此处 $a^\circ$ 是报告截面，区别于测试谱行 $a$。令 $\bar W$ 只对 $F$ 第一行作用 $W$。由 $WL=W$ 有 $\bar W DF(0)=0$。由[一次矩 (1)](reduction.md#常列方程和一次矩)有 $\bar W J Uu=l A_u$。故对实一形式和正定型
$$
        \alpha(x)[w]=l^{-1}\langle A_w,\bar W G(x)\rangle,\qquad
        M(w,v)=\langle A_w,A_v\rangle
$$
有
$$
       \alpha(x_i)=M(\,\cdot\,,v_i)+o(d_i)
$$
于趋于基场的折扣峰，$v_i=x_{i+1}-x_i$。另一方面，由 (7)
$$
       \alpha(x)=D H(x)+o(|x|^2),\qquad
       H(x)=\frac{2\pi\log b}{3l}\mathcal C(A_x,A_x,A_x).             \tag{8}
$$
截面二次导数前的系数是 $\bar W DF(0)$，所以无需计算该导数。

若 $G_2(x)=D^2G(0)[x,x]/2$ 在单位球面无零点，峰处 $|x_i|^2\asymp d_i$。特别地，下列条件已充分
$$
        \mathcal C(A_u,A_u,A_w)=0\quad\text{对所有 }w
                               \quad\Longrightarrow\quad u=0.
$$
即使此条件失败，多余报告限制也可能使 $G_2$ 无零点。在这些情形，(8) 给 $DH(x_i)v_i\gtrsim d_i^2$，两端 $|H|=O(d_i^{3/2})$。因 $D^2H(0)=0$，按[径向势的访问求和](radial.md#访问长度和首出)得长度至多 $C(e_a^{1/2}+e_b^{1/2})$。加后向刚性即得全列收敛。

还有一个不要求无零点的结论。若报告方程为 $C^3$，(8) 的误差为 $O(|x|^3)$。只要所有上述峰列都有 $|x_i|^3=o(d_i)$，仍有 $DH(x_i)v_i\gtrsim d_i^2$。由齐次性，
$$
         |H(x_i)|\le |x_i|\|DH(x_i)\|/3=O(d_i^{4/3}),
$$
另一个端点增加至多 $O(d_i^2)$。改用 $\operatorname{sgn}(H)|H|^{1/4}$ 得访问长度至多 $C(e_a^{1/3}+e_b^{1/3})$。故在以上假设下若不收敛，必有趋于基场的峰列满足
$$
        d_i=O(|x_i|^3),\qquad
        G_2(x_i/|x_i|)=O(|x_i|),
$$
每个单位方向极限都落在三点数的二次零锥中。仅有对数响应尚不能处理该锥上的更高阶运动。
