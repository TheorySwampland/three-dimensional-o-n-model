# 全部标准类时方向的反向乘子与角能量

**研究推导，待复核。** 三维自由 XY 在 $\beta_\chi$ 取 [W](../normalization.md)。采用[类时重数](../weakform/timelike.md)和[两份共轭](../weakform/lens.md)的记号。$d=\Delta-1/2$，$\nu=1-d$，$B=B_\infty$ 表外整过去锥的模偏移，在类时质量重数 $\mathcal W$ 的标准部分 $\mathcal W_s=s\mathcal W$ 上自伴。它与[正半径算子笔](../atlas/pencil.md)的一次项不同。外整过去锥模共轭在 $(p,k,m)$ 表示中逐点作用为 $j_s$。右楔模共轭在相同表示中为 $k$ 反号及 $\mathcal W$ 上的共轭 $c$。特别 $j_s B j_s=-B$。记一次磁方向为单位向量 $e\in\mathcal W$，$ce=e$。

## 角方向间的闭算子

置
$$
     j_*=e^{i\pi\Delta}j_s,\qquad
     Z=cj_*e^{\pi B}:\operatorname{Dom}e^{\pi B}\subset\mathcal W_s
                                                     \longrightarrow\mathcal W .
$$
前面的两个共轭相乘为线性等距。$Z$ 闭、单射，值域在 $c\mathcal W_s$ 中稠密，且
$$
 \boxed{\begin{aligned}
      Z^*Z&=e^{2\pi B},\qquad Z^{-1}=cZc
                                  &&\text{按各自定义域},\\
      e&\in\operatorname{Dom}Z^*,\qquad Z^*e=se .
 \end{aligned}}                                                      \tag{1}
$$
事实上 $S=j_*e^{-\pi B}$ 为闭反线性对合，伴随 $S^*=j_*e^{\pi B}$ 也是对合，$Z=c S^*$。这里 $Z^*$ 从 $\mathcal W$ 的子域映到 $\mathcal W_s$，为 $S s c$。由[整锥模共轭的磁腿 (5)](terminal.md#物理模共轭的同一系数)，$j_*se=e^{-\pi B}se$。因此 $S se=se$，给 (1)。

记 $J_w$ 为将一次的标量 $r$ 输入先经 $\mathcal H_N$ 转到质量 $m$，再乘恒角向量 $w\in\mathcal W$ 嵌入实际质量空间的映射。$J_e=J$ 是磁嵌入，任意两方向有 $J_v^*J_w=\langle v,w\rangle 1$。在对数半径的 Fourier 坐标中，投到实际正半径后的符号为 $U(t)w$，$U(t)$ 用[全部类时谱](../weakform/timelike.md#两份重数)的定义。没有对所有 $J_w$ 假设磁方向的单向谱序。

## 全部标准方向的反向支撑

用[半轴 Hilbert 变换](../weakform/reverse.md#结论) $\mathcal L$，对任意 $w\in\operatorname{Dom}Z$ 令
$$
      V_w=J_w\frac{1-i\mathcal L}{2}
                       +J_{Zw}\frac{1+i\mathcal L}{2}.
$$
则
$$
          \boxed{\qquad
             \mathbf1_{R\le a} V_w\mathbf1_{r>a}=0
                                      \qquad(a\ge0) .
              \qquad}                                               \tag{2}
$$
这一步不要求磁向量在 $B$ 的谱表示中循环。

为证 (2)，先取 $w=S^*w$，即 $w=j_*e^{\pi B}w$，故 $Zw=cw$。设 $E_1^-$ 是一次过去锥的标准实空间。对任意 $\xi\in E_1^-$，在类时坐标中 $\xi\otimes j_*w$ 属外整过去锥标准部分的实空间。确实该部分模半幂为 $e^{\pi(D-B)}$，$D$ 在标量槽为一次伸缩生成元 $D_1$。整锥共轭是一次共轭 $j_1$ 与 $j_*$ 的张量积，由[一次锥共轭](../modular/cone.md#未来锥的一次空间)的过去版本，标量共轭相位为 $e^{-i\pi\Delta}$。故 Tomita 算子在这份乘积上为 $j_1 e^{\pi D_1}$ 和 $S$ 的乘积，两槽分别固定，第二槽用 $S j_*w=e^{\pi B}w=j_*w$。标准实空间加退化部的分解见[递增性与退化部](../atlas/detector.md#递增性与退化部)。

因此 $j_1\xi\otimes w$ 在整锥实空间的辛补中。尤其取未来锥内的一次实磁窗，乘 $e^{-i\pi\Delta}$ 及方向 $w$，得到每个外截锥的辛补向量。于是[未来窗贴到光面](../weakform/reverse.md#未来磁窗贴到光面)中的 (3)–(4) 及[分数次因子的消去](../weakform/reverse.md#去掉分数次因子)均可直接用 $J_w$ 替换该处的 $T_\theta$，所需前提是普通标量磁谱、相位及辛补归属。$J_w$ 的共轭为 $J_{cw}$，恰得 (2)。

任意 $w\in\operatorname{Dom}Z$ 可分解为 $w_1+iw_2$，$w_1=(w+S^*w)/2$，$w_2=(w-S^*w)/(2i)$ 都由 $S^*$ 固定。$V_w$ 按 $w$ 复线性，故 (2) 对整个所述图域成立。

## 两条平行线上精确的 Gram

置 $\chi(t)=e^{\pi(t+id)}$。由反向支撑，$V_w$ 输出没有零半径分量，其正半径的符号延为下半平面有界全纯向量 $v_w(z)$，上界为 $C_d(\|w\|+\|Zw\|)$。记 $\mathfrak a_t$ 为[正半径算子笔](../atlas/pencil.md#结论)的能量形式。则对几乎每个实 $t$，
$$
 \boxed{\begin{aligned}
       v_w(t)&=U(t)\frac{w-\chi(t)Zw}{1-\chi(t)},\\
       \|v_w(t)\|^2&=\frac{\|w-\chi(t)Zw\|^2}{|1-\chi(t)|^2},\\
       \mathfrak a_t[v_w(t-i)]
          &=(t^2+\nu^2)\frac{\|w+\chi(t)Zw\|^2}{|1+\chi(t)|^2}.
 \end{aligned}}                                                      \tag{3}
$$
三式可在同一满测集上对全部 $w\in\operatorname{Dom}Z$ 使用，两份平方公式均可极化。

第一行用[半轴乘子](../weakform/reverse.md#对数半径表示)，$a=(1-i\mathcal L)/2$ 的符号是 $1/(1-\chi(t))$，另一项是 $1-a$。即使 $U(t)$ 在全部类时方向仅为收缩，第二式仍取等。事实上对任意标量输入 $f$，由质量表示的 Gram，
$$
        \|V_w f\|^2=
           \int \frac{\|w-\chi(t)Zw\|^2}{|1-\chi(t)|^2}
                                                       |\widehat f(t)|^2dt ,
$$
没有先投到正半径。由 (2) 在 $a=0$ 的结论，左侧完全由正半径给出，故得第二式。第三式用[两份 Bessel 扩张的能量线公式 (5)](bessel.md#临界能量线上的精确值)，把其中两份嵌入的质量角向量换成 $(w+Zw)/2$ 和 $(w-Zw)/(2i)$。该处证明只用质量和伸缩交织以及反向支撑，允许复系数。$\chi(t-i)=-\chi(t)$ 给出第三式的加号。为同时读取全部方向，先在图范数可数稠密子集的有理复线性张成上使用等式；用右侧的连续性及 $\mathfrak a_t$ 闭性取图极限即可。

还有对任何 $\Im z<0$ 的关系
$$
          \langle\mathfrak u(\bar z),v_w(z)\rangle
                             =\langle e,w\rangle .                 \tag{4}
$$
由 (1) 知 $\langle e,Zw\rangle=\langle e,w\rangle$，所以 $J^*V_w=\langle e,w\rangle 1$，循[解析左逆](inverse.md#一次标量积)的证明即可。

## 只用质量重数空间的检验

令 $\mathcal G_t$ 为 $\overline{\operatorname{ran}(1-\chi(t)Z)}$，其中恒等表示 $\mathcal W_s$ 到 $\mathcal W$ 的包含。按 (3)，$U(t)$ 在 $\mathcal G_t$ 上等距，且
$$
          \mathcal G_t^\perp=
                   \{\,b\in\operatorname{Dom}Z^*:
                           s b=\overline{\chi(t)} Z^* b\,\}.       \tag{5}
$$
于是凡有零半径漏失的质量方向，其零半径符号的伴随像都落在 (5)。更具体地，$1-U(t)^*U(t)$ 是零半径的压缩，属正收缩且像在 $\mathcal G_t^\perp$，因此磁方向的实边漏失至多为
$\|\mathbf1_{\mathcal G_t^\perp}e\|^2$。这不要求零半径扇区预先约化质量。

还可只用 $Z$ 的图估计内部亏损。令 $z=x-iy,\ y>0$，$P_y$ 是普通 Poisson 核，定义
$$
       \mathcal D_z(w)=\int P_y(x-t)
                 \left\|e-\frac{w-\chi(t)Zw}{1-\chi(t)}\right\|^2dt .
$$
则
$$
           1-\|\mathfrak u(\bar z)\|^2
                        \le\inf_{w\in\operatorname{Dom}Z}\mathcal D_z(w).
                                                                    \tag{6}
$$
确实用 $\|\mathfrak u(\bar z)-v_w(z)\|^2\ge0$，代入 (4)，再用 $\|v_w(z)\|^2$ 的实边 Poisson 上盖及 (3) 即得。这里的固定向量 $w$ 可以换成有界图范数值的下半平面全纯函数 $w(z)$，在积分中读其实边值。理由是 $\langle e,w(z)\rangle$ 同时按 Poisson 积分恢复，$v_{w(z)}(z)$ 也是有界全纯；边值可先在可数稠密集取共同满测集，再按 $V$ 在图范数下的一致界延拓。特别若沿一列 $x\to\infty$，$y=1$ 时任一种右侧为 $o(1/x)$，由[逐频下界](monotone.md#结论)即有全阶磁共形。未从 W 得出这一估计。

若 $\mathcal W_s=\mathcal W$，则 $Z$ 为同一空间内稠定闭算子，$Z^* e=e$。这时只需 $Z$ 满足
$$
         \operatorname{Dom}Z^*\subset\operatorname{Dom}Z,\qquad
                  \|Zb\|\le\|Z^*b\|\quad(b\in\operatorname{Dom}Z^*)
$$
即有共形。事实上代入 $e$ 并用 $\langle e,Ze\rangle=1$，得 $Ze=e$，再由 (1) 知 $e^{2\pi B}e=e$，故 $\rho(1)=1$，用[贴边取等](phase.md#整个频档的等式)。该条件可只对 $e$ 检验，特别正规性足够。没有把两个共轭的乘积本身当作正算子或正规算子。
