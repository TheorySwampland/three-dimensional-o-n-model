# 四根隐藏轴时转角能量本身不能一致控制方差

**研究推导，待复核。** 用[四次读数的一步转角极限](quartic.md#一步升图中连同转角导数取极限)。与[全部四轴重采的反例](observer.md)相比，这里还让读数沿共同转角的**一阶导数**趋零。全部读数可以递归写成多项式。辅助测试的次数随层数增加。

## 结论

任意 $N\ge5$。只读 $m=N-4$ 根可见轴 $z$，另四根为隐藏轴。写 $\mathcal D$ 为第一根可见轴与第一根隐藏轴间的共同转角导数。则在所有有限零场铁磁图和所有关于共同 $O(m)$ 不变的可见多项式 $F$ 上，
$$
        \boxed{\qquad
                 \sup \frac{\operatorname{Var} F}
                                    {E(\mathcal D F)^2}=\infty .
              \qquad}                                               \tag{1}
$$
可以取[逐层真实均场图](observer.md#结论)，保持各点等权的磁窗和传递性，并将谱顶限制在 $N+\epsilon$。也可以先取这些图再用[固定边强的三维诱导图模拟](../folded/model.md)实现 (1)，该版本不要求传递性及谱顶限制。

特别 $N=5$ 时有
$$
      \boxed{\quad
           \sup_\psi\frac{E Q_z(\nabla^2\psi,\nabla^2\psi)
                            -E W_z(\nabla^2\psi,\nabla^2\psi)}
                           {\|L\psi\|_2^2}=\infty .
          \quad}                                                    \tag{2}
$$
可取多项式 $\psi$，因为按[由方差反推](strict.md#证明)，分式的上确界至少是 (1) 减一。这与 $\|L\psi\|/\|\widetilde L\psi\|\to0$ 相容，但后者单独不能给 (2)。在层次图上可同时保持[全部确定矩阵的严格余量](matrix.md#真五分量的推论)。

## 多列的一步极限

使 $d=N-m$ 暂时任意。与[四次单列读数](quartic.md)一样，$Z$ 为旧磁窗，$k,\Delta$ 读单根轴的二阶及负四阶。对可见 $O(m)$ 不变、中心化读数 $B$，记
$$
    a_B=\frac{E B Z_{m+1}^2}{\sqrt\Delta},\qquad
    j_B=\frac{E B Z_1^2}{\sqrt\Delta},\qquad
    c_B=E B^2,\qquad e_B=E(\mathcal D B)^2 .
$$
$M$ 份副本作[真实临界窗提升](observer.md#一步后的条件负四阶)，令 $X=|Z'_{\rm vis}|^2$，$\langle\,\cdot\,\rangle_0$ 表扣新图均值。置
$$
           U_B=\left\langle M^{-1/2}\sum_{i=1}^M B(z^{(i)})
                                     -(j_B-a_B)X\right\rangle_0 .
$$
沿用 $Y$ 的密度正比于 $e^{-T|Y|^2-|Y|^4/2}$，$t=|Y|^2$。则[一步转角极限 (2)](quartic.md#一步升图中连同转角导数取极限)原样成立。只须在单份均值展开用
$$
            E_H B=\tfrac{\sqrt\Delta}2
                    \big(a_B|H|^2+(j_B-a_B)|H_{\rm vis}|^2\big)
                                            +O(|H|^4),
$$
由两块各自转动不变得出。$\mathcal D X$ 仍只涉及两根轴。因此
$$
           (U_B,\mathcal D U_B,X,\mathcal D X)
             \ \longrightarrow\
          (G_B+a_B(t-E t),\,B^\sharp,\,|Y_{\rm vis}|^2,\,2Y_1 Y_{m+1})
                                                                    \tag{3}
$$
在任意有限批旧测试的全部固定阶矩下成立。$G,B^\sharp,Y$ 三组独立，前两组中心高斯，协方差依次为旧测试的协方差和旧转角导数的协方差。

令 $h=(N-4)/2,\ \epsilon=T^{-1},\ ds=\epsilon^2$。取旧读数 $B,D$，对新读数作
$$
      B'=(1-\gamma\,ds)U_B+\rho\langle X\rangle_0+
                              b\epsilon\langle U_D^2\rangle_0 .
                                                                    \tag{4}
$$
则 $M\to\infty$ 后再取 $T\to\infty$，一步三个量的变化等于 $ds$ 乘下列右端加 $o(ds)$，
$$
 \begin{aligned}
    \dot a_B&=-(\gamma+h/2)a_B-(m/2)\rho+2b a_D^2,\\
    \dot c_B&=-2\gamma c_B+(N/2)a_B^2+m\rho a_B+(m/2)\rho^2
                                                  +2 b^2 c_D^2,\\
    \dot e_B&=-2\gamma e_B+\rho^2+4 b^2 c_D e_D .
 \end{aligned}                                                     \tag{5}
$$
可以取 $B=D$。相比[单列计算 (4)–(5)](quartic.md#二次辅助读数和四次主读数)，只需将 $a_{\langle X\rangle_0}$、$c_{\langle X\rangle_0}$ 和 $\operatorname{Cov}(U_B,X)$ 的首阶都乘以 $m$，因为 $X$ 为可见的 $m$ 根磁轴平方之和，异轴平方的协方差为 $O(ds^2)$。$e_{\langle X\rangle_0}$ 仍只有 $ds$ 的首阶。对 $B,D$ 混合项仍用 (3) 和高斯的奇矩为零。

## 辅助读数的方差增长

取 $d=4$，所以 $h=m/2$。从单枚单位球面与 $Z=s$ 起步，$D$ 选为
$$
            D=\frac{(1-|\Pi_{\rm vis}s|^2)/4-k}{\sqrt\Delta}.
$$
故 $c_D=a_D=m/4$，直接用 Beta 方差及 $\Delta=2/(N^2(N+2))$。设连续参数 $s\ge0$，写
$$
        R(s)=(1+m/4)e^{ms/2},\qquad r(s)=R(s)-1 .
$$
在 (4) 中对 $B=D$ 取
$$
                     \gamma=2r(s)-m/4,\quad
                              \rho=-R(s),\quad b=1 .
$$
直接代入 (5) 得到解
$$
        a_D=c_D=r(s),\qquad
                      \dot e_D=(m/2)e_D+R(s)^2.
$$
例如第二式的自乘项 $2c_D^2$ 不可略。正是它和 $\gamma$ 的作用共同消去 $r^2$ 的漂移。第三式给 $e_D=O_m(R(s)^2)$。

## 主读数的能量可积

令另一个 $F$ 自零开始，对 $B=F$ 取
$$
                     \gamma=\rho=0,\qquad b=\frac{m}{8r(s)^2}.
$$
这次 (5) 成为
$$
    \dot a_F=\tfrac m4(1-a_F),\qquad
    \dot c_F=\tfrac N2 a_F^2+\frac{m^2}{32r(s)^2},\qquad
    \dot e_F=\frac{m^2 e_D}{16 r(s)^3} .
$$
因此 $a_F\to1$，$c_F$ 随 $s$ 线性增长，而 $e_F$ 在全程有界。具体地，最后一式右端为 $O_m(e^{-ms/2})$。对任意有限的终点 $s_*$，上面的参数都是有界光滑时间函数。按[连续极限的论证](quartic.md#连续极限及长段比值)，先实现每个固定 $s_*$ 上的 Euler 极限，再令 $s_*$ 增大，即得 (1)。每个有限步数和参数的组合都可选取足够多的有限副本。多项式次数只会影响这一步选多大的副本数，不影响矩极限的适用。

将测试按方差归一。由两块各自转动不变，其余 $4m$ 份跨块转角的能量都与本页相同，块内共同转角能量为零。用有界次坐标平面转角及 Cauchy 可知 $F$ 与整体旋转平均之差在平方均值下趋零。由于 $F$ 只读 $m$ 维投影，该平均本身是任意四轴重采能量趋零的非平凡信号。另因 (1) 只读固定多项式及其一次转角导数的矩，转到三维模拟时不必传递任何后验或反算子。

本页没有把多列读数压到逐点长度，也没有做单调化。在原来的层次图上，[单调读数的一致余量](reveal.md)仍然成立。
