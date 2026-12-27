# 两条真实桥之间另加一段的整体费用

**研究推导，待复核。** 采用[一处三臂接点](graft.md#一处真正的三臂接点)的三维最近邻零场三、四分量、偶周期磁化率端点同温周期热力学极限、W、$3/2<\rho<2$ 宽二荷纪录、向外条件和有效图 $q$。仍取任意非负 $W$ 及非负光滑 $f$，$V_q(W,f)=1$。$K$ 是 $f$ 正集内的紧盒，$X,Y\subset K$ 两座盒的第一坐标间距至少 $\delta>0$。以下 $g=g_s,\ b=b_s,\ e=b/\sqrt g,\ m=s^3 b$。在 $q$ 上真实共表一根 $W\to f$、一根 $f\to f$，未归一测度为 $\Pi$。格点 $x,y$ 的原始时间分别写 $T_x,T'_y$，末图写 $p_*$。

## 在两路之间接弦

令
$$
      S_{XY}=\frac{1}{m^2 e^2}
           \sum_{x\in sX,\,y\in sY} T_x T'_y\,V_{p_*}(x,y).
$$
则
$$
                 \boxed{\qquad \int S_{XY}\,d\Pi\lesssim_\delta1 .
                         \qquad}                                    \tag{1}
$$
它与[一条弱桥内部加弦 (3)](../axispair/chord.md#旧路后的一根弱桥)的规范相同。这里两路要用同一张实际余量表。这个结论没有二荷比的损失。

用 $\nu$ 表单根 $W\to f$ 的概率，$p$ 表单根读完后的末图。在任一表 $p$ 写
$$
                 R_p(x,y)=\tfrac12\langle z_x z_y\bar z_f^2\rangle_p
$$
为从 $x,y$ 分别到 $f$ 的指定共表质量。另有按固定两格点的恒等式和界
$$
 \begin{aligned}
     \int T_xT'_y V_{p_*}(x,y)\,d\Pi
          &=\int T_{x\to y}\, R_p(x,y)\,d\nu\\
          &\lesssim_\delta e^2\big[D_{xy}+b(m_x+m_y)\big],\\
    D_{xy}&=\mathbb E_\nu T_xT_y,\qquad m_x=\mathbb E_\nu T_x .
 \end{aligned}                                                       \tag{2}
$$
$T_{x\to y}$ 只计原桥先 $x$ 后 $y$ 的两次原始时间。确实在两路各切一刀，取第一路从 $W$ 到 $x$ 的前段，接弦至 $y$，再接第二路到 $f$ 的后段。剩下第一路后段和第二路倒读的前段，正好是单根末图上的两臂。反过来，在单根先 $x$ 后 $y$ 切开，卸下中间段，把这两臂接在两头即可。各段时间按[绝对时间密度 (4)](../traceaxis/active.md#普通链的绝对时间)逐处共用。因而该等号还可以保留各段全部停留、位置及任意共同筛选。

## 六枚可选标签

记
$$
      A=z_x,\quad B=\bar z_y,\quad H=A^2 B^2,\qquad
                          U_h=s_h^1+\mathrm i s_h^3 .
$$
各腿含实际长度。四枚普通外腿用 $U_W,U_f,U_f,U_f$，相互的颜色收缩为零，接 $A$ 或 $B$ 时均为 $1/2$。于是按所有实色配法的非负性，
$$
      \int T_{x\to y}R_p(x,y)\,d\nu
             \ \le\ 16\langle H A B U_W U_f^3\rangle_q .             \tag{3}
$$
指定接法在 $x$ 收 $W,f$，在 $y$ 收两枚 $f$，还余一条 $xy$。不需要放大 $W$。

以 $C_2=\langle H\rangle_q\asymp_\delta b^2$ 为分母。定义
$$
            M=1+(m_x+m_y)/b+D_{xy}/b^2 .
$$
在六份有编号标签 $A,B,U_W,U_f,U_f,U_f$ 上依次取价格 $e,e,M,1,1,1$。则任取两份不同编号的 $L,R$ 有
$$
        \frac{\langle H L R\rangle_q}{C_2}
                           \lesssim_\delta {\rm price}(L){\rm price}(R).         \tag{4}
$$

* 两枚普通腿。$U_W,U_f$ 时分子恰为 $D_{xy}$，见[弦的四标签展开](../axispair/chord.md#有限图比较)。两枚 $U_f$ 时同理，改为普通 $f\to f$ 桥的两枚时间。后者至多为 $\langle H z_f\bar z_f\rangle_q$ 的固定倍，因为可指定 $x,y$ 两种次序之一，另一种由倒读得到。按[真点及磁窗的合格角词](../frame/chamber.md#结论)上界为 $O_\delta(b^2)$。
* $A,B$ 两枚。$\langle H A B\rangle_q\le 3 C_2^2/(2V_q(x,y))$，而 $V_q(x,y)\asymp_\delta g$。
* 例如 $A,U_h$。配平后只有 $U_h$ 沿 $\bar z_h$ 的那一半。由同一[单侧 Rayleigh 比较](../axispair/chord.md#有限图比较)，
  $$
     \langle H A U_h\rangle_q
          \le \frac{3 C_2}{2 V_q(x,y)}B_x^q(y,h).
  $$
  普通终窗满足 $B_x^q(y,f)\lesssim_\delta b\sqrt g$，弱腿满足
  $B_x^q(y,W)\lesssim_\delta\sqrt g\,m_x$，见该页 (3) 的证明。换 $x,y$ 同理。

给第 $j$ 份标签 $L_j$ 除以自己的价格，考虑
$$
            C_2^{-1}\left\langle H\prod_{j=1}^6
               (1+t L_j/{\rm price}(L_j))\right\rangle_q .
$$
按[公共纵轴与一次截断](../blocktilt/diamond.md#四个标签的平方根)，这是右半平面稳定的偶多项式，系数非负。常数项一，二次系数有界，写成至多三份 $1+\lambda t^2$ 的乘积就知六次项有界。还原价格，(3) 至多是 $C_\delta b^2 e^2 M$。多出的 $b^2$ 项可以在 (2) 省掉。确实仅把 $U_W$ 的价格改为 $(m_x+m_y)/b+D_{xy}/b^2$ 仍有 (4)，价格为零时先加任意小正数。故得 (2)。按[弱桥时间高矩](../frame/restart.md#多添普通桥)对 $x,y$ 求和得到 (1)。

## 末图上两条非弱续臂

在 $\nu$ 上以定标时间取 $t<u$，$x=I_t\in sX,\ y=I_u\in sY$。写 $h_x=V_p(x,f),h_y=V_p(y,f)$。任意固定 $c>0$，在 $h_x,h_y\ge c e$ 上，
$$
          \boxed{\qquad
            R_p(x,y)/(h_x h_y)\longrightarrow 1
                              \quad\text{依 }\nu\,dt\,du\text{ 测度} .
                   \qquad}                                         \tag{5}
$$
这一步需要两点都在单根末图上读取。给该图加场 $l(z_f+\bar z_f)$，记 $V_l,R_l$ 为同样的指定桥读数，场在余表取，除以加场配分比。由[同异号比较 (3)](../overlap/meeting.md#反号腿与有限图比较)，
$$
   0\le V_l(x,f)V_l(y,f)-R_l(x,y)\le l^{-2} V_l(x,y).
$$
这里 $R_l\le R_p,\ V_l(x,y)\le V_p(x,y)$。把场放在一根实轴，另一块取圆周。给出平方半径后，指定桥的零场读数分别为同号两正两负角词的一半、角二点。两者随圆周半径递增。实场的配分比随补块半径递增，用[两块格条件](../saturation/weak/passive.md#一份正实部不等式)即可。取 $l=0$ 时两臂的乘积上界仍由同号比较成立。

固定 $l$ 时 $V_l(x,f)/h_x,\ V_l(y,f)/h_y$ 一致趋一依概率，因[单弱腿谱表示](../overlap/relative.md#先不追求小量)在末图只用 $f$ 的第四亏损。它在 $\nu$ 下趋零，由[一根弱腿的末图](../arrival/linear.md#结论)。时间高矩允许再乘两枚时间。另一方面 $V_p(x,y)/e^2$ 按[单桥的弦 (3)](../axispair/chord.md#旧路后的一根弱桥)紧。最后令 $l\to\infty$ 即得 (5)。
