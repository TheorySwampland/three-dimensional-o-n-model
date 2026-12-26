# 一个表面压强同时读出两种阈值

研究推导，待复核。三维最近邻单位球面，任意固定有限 $N\ge2$。在边长为偶数 $L$ 的周期立方盒中沿第一轴平分两半，$A=L^2$。沿用[互补单荷](shore.md)的 $D(p,q)$ 及 $\zeta=X+\mathrm iY$。取 $h>0$，
$$
    D_L(h)=\log\left\langle \exp\left\{
                      h\sum_{+}\zeta_i+h\sum_{-}\bar\zeta_i
                                \right\}\right\rangle_0,\qquad
     \Sigma_\beta(h)=\lim_{L\to\infty}\frac{D_L(h)}{A}.
$$
取两张相对的接缝，分母只除单面面积。虽然指数中有虚相位，配分的两类荷展开系数均非负。

## 结论

此极限存在，关于 $(\beta,h)\in(0,\infty)^2$ 连续，且关于 $h$ 实解析。令 $m=m_*(\beta)$，$\rho$ 为体刚度，则
$$
 \boxed{\begin{aligned}
      \beta\in\mathcal D_N
       &\iff\lim_{h\downarrow0}\frac{\Sigma_\beta(h)}{h^2}=\infty,\\
      \lim_{h\downarrow0}\frac{\Sigma_\beta(h)}{\sqrt h}
       &=8\sqrt{2\rho m},\\
      \lim_{h\to\infty}\frac{\Sigma_\beta(h)}{h^{2/3}}
       &=6(\beta/2)^{1/3}.
 \end{aligned}}                                                       \tag{1}
$$
第二个极限严格正当且仅当 $m>0$，由[剩余刚度与磁化](../../../ising-to-o-n/work/uniform-phase-diagram/ordering/stiffness.md)。首行可加强成
$$
 \begin{cases}
    \displaystyle
    \Sigma_\beta(h)=\frac{2 h^2}N
                \sum_{x\in\mathbb Z^3}|x_1|G(x)+O_\beta(h^4),
                                                  &\beta\notin\mathcal D_N,\\
    \displaystyle
    \Sigma_\beta(h)\ge c_\beta h^2[\log(1/h)]^{3/2},
                                                  &\beta\in\mathcal D_N
 \end{cases}                                                         \tag{2}
$$
对充分小的正 $h$ 成立。$G$ 为零场偶周期极限点积。下面的构造也给出[按面积计数的角根极限](area.md)。没有把两个阈值预先视为同一个点。

## 逐层的粗上界与截断

逐层取非负源 $p_n,q_n$ 和周期实数表 $\alpha_n$。按[逐层变换](shore.md#任意逐层源的上界)移动虚角后，直接对被积式取模得
$$
 \frac{D(p,q)}A\le\sum_n\left[
    p_n e^{-\alpha_n}+q_n e^{\alpha_n}
              +\beta(\cosh(\alpha_n-\alpha_{n+1})-1)\right].
                                                                    \tag{3}
$$
这只需平面分量长度至多一。先把每半的源限于最靠近两缝的各 $K$ 层，记两表为 $p,q$。对固定有界强度与温区，$K\ge2,\ L\ge8K$ 时
$$
          0\le D_L(h)-D(p,q)
                     \le C A\,\frac{\log^2(2K)}K .                 \tag{4}
$$
下界由非负系数。上界用[单表次可加性 (6)](liouville.md#沿横场方向延拓)，只须控制一半删掉的远处源与另一半的全源的增压，两份相加。以正荷远处、负荷全半盒为例，两支撑在圆上由两个长度 $K$ 的空隙分离。在两支撑上分别取
$$
            \alpha_n=\pm 2\log(K+d_n)
$$
其中 $d_n$ 是在所属区间中离最近端层的距离，正荷取正号。在各空隙上线性内插。则 (3) 的源项和支撑内的梯度平方和各为 $O(K^{-1})$，空隙内为 $O(K^{-1}\log^2(2K))$，即得 (4)。

## 紧支源和齐次参考

取 $w_i=b$ 为全图恒定，$0<b\le1$。令 $U=D(p,w),\ V_0=D(w,q)$，则
$$
  -\min(U,V_0)\le D(p+w,q+w)-D(w,w)-D(p,q)\le U+V_0 .                \tag{5}
$$
右侧用两次单表次可加性。左侧用[异号二阶偏导非负](../neutrality/slab.md#任意两张正荷源表)，有
$$
    D(p+w,q+w)\ge D(p+w,q)+D(w,q+w)-D(w,q).
$$
两正项分别不小于 $D(p,q),D(w,w)$，再交换两表即可。取零坐标用连续性。在 (3) 中用
$\alpha_n=\tfrac12\log(1/b)-2\log(1+b^{1/4}\operatorname{dist}(n,S))$，
$S$ 为两缝附近保留的层并，可得
$$
           U+V_0\le C_{K,h} A\, b^{1/4}.
$$
确实 $p_n e^{-\alpha_n}$ 至多 $h\sqrt b$ 且只在 $S$ 出现，$w_n e^{\alpha_n}$ 和梯度平方都至多 $C\sqrt b(1+b^{1/4}\operatorname{dist}(n,S))^{-2}$。对 $V_0$ 反号即可。

固定 $K,b$。考虑 $A^{-1}[D(w+t p,w+t q)-D(w,w)]$。在 $\operatorname{Re}t>-b/h$ 由[两荷源锥管](../../../ising-to-o-n/work/continuity/cone-source.md#两个独立荷源及定向作用)可取全纯对数，复紧集上由非负展开将 $t$ 改为 $|t|$ 给出实部上界。此上界在 $L$ 上一致，由 (5) 和 $D(p,q)\le\sum_i(p_i+q_i)$ 即可。其在 $t=0$ 处的每阶 Taylor 系数都收敛。事实上基点是齐次正实场 $2bX$。固定数目单点腿的连接函数随位置组的直径指数衰减，且有局部极限。此处用[实场横向指数界和局部收敛](../../../ising-to-o-n/work/ising-ii/positive.md)及[共同观测集比较](../../../ising-to-o-n/work/continuity/predict-ward.md#一任意共同的观测集)。将各点分成间距至少为直径的一个固定比例的两组，换成独立后累积量为零，固定阶数下只产生指数小的误差。因源只在固定厚度的层上，平移一根腿后余下的位移和一致可积，两条缝间的交叉项消失。上述理由对任意 $\beta_L\to\beta>0$ 同样成立。

由正规族唯一性可取 $t=1$ 的极限。先用 (5) 送 $b\downarrow0$，再用 (4) 送 $K\to\infty$，即得面积极限及其随温度的连续性。关于复 $h$ 的右半平面，同样由锥管给 $D_L(h)$ 的全纯对数，零源位置先补严格正数再用 Hurwitz，正轴非零排除恒零。实部用 $D_L(|h|)$ 界定，故 $D_L(h)/A$ 也复紧收敛，实轴上连续且实解析。若 $h_j\downarrow0$，取二次幂 $L_j$ 充分大使 $L_j\sqrt{h_j}\to\infty$ 且归一面积极限误差为 $o(\sqrt{h_j})$，由[表面项 (1)](shore.md#结论)得到 (1) 第二行。

## 两层虚场的下界

只保留同一条接缝两侧各一层，令 $S_+,S_-$ 临时表示这两层各自的自旋和。则
$$
       D_L(h)\ge
          \log\left\langle
              e^{h(S_+^X+S_-^X)}\right\rangle_0
                        -\frac{A h^2}{2\beta}.                     \tag{6}
$$
缩小源用正系数。对两条接缝的每条跨边分别引入独立标准高斯向量 $y_e$，以
$$
      e^{\beta s\cdot s'}
           =e^{-\beta}\int e^{\sqrt\beta\,y\cdot(s+s')}\,d\gamma(y)
$$
分成两个镜像半盒。令 $\Psi(y)$ 为只在保留层加实源 $hX$ 的半盒积分，两层实源的未归一配分正比于 $\int|\Psi(y)|^2 d\gamma(y)$。在保留缝的每条边将 $y_e$ 的 $Y$ 坐标移为 $y_e+\mathrm i h/\sqrt\beta$，另一半取共轭，正好产生两项相反的虚场。以 $\delta$ 记实位移表，置 $f(y)=e^{-|y|^2/4}\Psi(y)$，复化时平方用双线性式。故新旧配分之比为
$$
        e^{-|\delta|^2/2}\frac{\int|f(y+\mathrm i\delta)|^2\,dy}
                                {\int|f(y)|^2\,dy}
                              \ge e^{-|\delta|^2/2}.
$$
确实 $f$ 在实轴为实，高斯因子乘至多指数增长的整函数允许平移，Plancherel 把分子写成 $|\widehat f(k)|^2$ 对 $\cosh(2\delta\cdot k)$ 的积分。由 $|\delta|^2=A h^2/\beta$ 得 (6)。

设 $\beta\in\mathcal D_N$。在 (6) 的实场项只留一层，再取其中的 $l\times l$ 正方形 $B$，$l$ 为二次幂。前一步用普通实坐标偶幂展开。后一步用[反射铺满](../../../ising-to-o-n/work/continuity/massless-square.md#四每点压强与大盒)只在层内两轴施行，取 $L$ 为充分大的二次幂，再送 $L$ 趋无穷，得
$$
       \Sigma_\beta(h)+\frac{h^2}{2\beta}
          \ge \frac1{l^2}\log
            \left(1+\frac{h^2}{2N}\sum_{x,y\in B} G(x-y)\right).
$$
写 $g(j)=G(j e_1),\ X_r=\sum_{|x|_\infty\le r} G(x)$。由[轴值与盒和 (1)](../response/annulus.md)及 $r^3g(r)\le C X_r$，有 $X_r/r\ge c\sqrt{\log r}$。于是
$$
    (\log l)^{3/2}
          \lesssim\sum_{2^j\le l/8}\frac{X_{2^j}}{2^j}
          \lesssim 1+\sum_{k\le l/8} k g(k)
          \lesssim l^{-2}\sum_{x,y\in B}G(x-y).
$$
第二步用 $G(x)\le g(|x|_\infty)$ 并交换求和。第三步在层内用 $G(x)\ge g(|x|_1)$ 及每个此类位移有至少 $c l^2$ 对实现。取 $l\asymp h^{-1/2}$，对数中的增加量有界，即得 (2) 第二行。

在 $\beta\notin\mathcal D_N$，由[任意复向量场的无零区](../disorder/stable.md)可让 $D_L(h)$ 进入统一的复小圆盘。实部由 $D_L(|h|)$ 控制，(4) 和保留层的粗界使除面积后成为正规族。配分为偶函数，二次系数除以 $A$ 等于
$$
            \frac{2}{N A}\sum_{i\in+,\,j\in-}G_L(i-j).
$$
每个最短代表 $x$ 的此类点对数为 $A|x_1|$。由同一无零区定理的统一指数尾得 (2) 首行，完成两种阈值的读法。

## 大源的局部首项

(1) 末行在取面积极限前也成立，误差可取 $O_\beta(h^{1/3}+\log(2+h))$，常数在正紧温区及充分大偶宽度上一致。置 $a=\tfrac13\log(2h/\beta)$。对每半盒按离接缝最近端层的深度 $z=0,1,\ldots$，在 (3) 取绝对值为
$$
                a,\quad 2a,\quad 3a+2\log(z-1)\quad(z\ge2)
$$
的 $\alpha$，符号同半盒。每条缝上两端层的主项合计为 $2h e^{-a}+\beta e^{2a}/2=3(\beta/2)^{1/3} h^{2/3}$。其余两道深度跳跃和深度一的源合计至多 $O_\beta(h^{1/3})$，更深处用平方可和的差分和源上界。两条缝相加得上界。

下界只取两缝上 $2A$ 个独立邻点对，每对只保留跨缝一条键和一正一负两枚源，其余格点保留真空配分。删去所有接触所用端点的其它边，只在分子上用配对展开非负，分母用有界相互作用支付 $e^{C_\beta A}$。对每对取 $k$ 份定向平面边副本和两端各 $k$ 份场副本，方向使各点荷守恒，得到
$$
         \frac{(\beta h^2/2)^k}{(k!)^3}
                     \left(\int|\zeta|^{2k}\,d\sigma\right)^2 .
$$
单球面矩为 $k!/(N/2)_k$，取 $k=\lfloor(\beta h^2/2)^{1/3}\rfloor$，Stirling 公式给出所需下界。特别 $\Sigma_\beta(h)>0$ 对每个 $h>0$ 成立，因为它不减、在正轴实解析且不恒零。
