# 分成两份径向质量的算子例子

**范围检验，待复核。** 这里展示[质量窗局域性](local.md)、[弱交换子的有限相对界](operator.md)及[磁点原位只改标量](response.md)在抽象质量表示上可以同时成立而仍有常数亏损。例子只给出质量、半径、伸缩和一次嵌入，不声称有对应的磁网、局部自旋场、光面形状或格点压强。它也没有给出违背 W 到共形推论的 XY 模型。

## 两个 Hankel 变量

任取 $\ell=\Delta-1/2\in(0,1/4)$，分成 $h+g=\ell$，$h,g>0$。令
$$
        \mathcal K=L^2(a^{2h-1}da\, b^{2g-1}db),\qquad
        \mathsf M^2=a^2+b^2\qquad (a,b>0).
$$
此处 $b$ 是第二个质量坐标。$I f=c_0 f((a^2+b^2)^{1/2})$，取 $c_0>0$ 使其为从 $L^2(m^{2\ell-1}dm)$ 的等距。按正象限极坐标，
$$
                c_0^{-2}=\int_0^{\pi/2}
                              \cos^{2h-1}\theta\sin^{2g-1}\theta\,d\theta.
$$
用 $S_t\xi(a,b)=e^{\ell t}\xi(e^ta,e^tb)$。对每个 $s>0$ 采用[一次 Hankel 对合](../atlas/causal.md#标量的一次坐标) $\mathcal H_{2s}$，把单变量 $e^{-\beta a^2}$ 送到 $(2\beta)^{-s}e^{-r^2/(4\beta)}$。定义 $R$ 在第一变量变换后为乘 $r$，$R_1$ 在一次空间作 $\mathcal H_{2\ell}$ 后为乘 $r_1$。因此 $\ker R=0$，$S_t^* R S_t=e^t R$。两变量一同变换时
$$
      (\mathcal H_{2h}\otimes\mathcal H_{2g}) I=I\mathcal H_{2\ell},
$$
因为高斯上成立且高斯张成稠密。在该表示中 $r\le r_1=(r^2+\varrho^2)^{1/2}$，$\varrho$ 为第二个 Hankel 坐标，故有同阈值下区间的谱序
$$
       I\mathbf1_{[0,d]}(R_1)\mathcal K_1
                            \subset\mathbf1_{[0,d]}(R)\mathcal K
                           \quad(d>0).
$$
但同一极坐标的角平均给
$$
          \|RI f\|^2=\frac h\ell\|R_1 f\|^2 .
$$
确实 $\cos^2\theta$ 的加权平均是 $h/(h+g)$。于是 $b_o\equiv g/\ell>0$，有[两质量窗局域性 (1)](local.md#只在一枚磁腿上假定局域性)。

## 一次项和常数项

现在只变换第一变量。在 $(r,b)$ 坐标，
$$
             \mathsf M^2=-\partial_r^2-(2h-1)r^{-1}\partial_r+b^2
$$
在正半径内部按微分式计算，端点取上述 Hankel 自伴实现。置 $x=\log r,\ z=\log b+x$，将波函数乘 $r^h b^g$ 换成 $dx\,dz$。于是
$$
   S_t v(x,z)=v(x-t,z),\qquad
   R\mathsf M^2 R=(P_x+P_z)^2+(1-h)^2+e^{2z},\quad P_j=-i\partial_j .
$$
直接在正半径紧支光滑张量上微分得到该式。也可把它解释为[正半径形式](../modular/pencil.md)的闭包。事实上 $x$ 在紧段时，原来的 $r$ 微分是常规加权一阶 Sobolev 形式，另有乘 $b$ 的平方范数。先截第二变量后作紧支光滑逼近即可。故
$$
       B/2=P_z,\qquad C=P_z^2+(1-h)^2+e^{2z}.
$$
$C$ 取闭形式和。$i[P_z,C]=2e^{2z}$ 在紧支光滑函数上成立，并以形式成立于 $C$ 的有界谱带上。具体地，$P_z$ 在 $C$ 的形式域上是到 Hilbert 空间的有界算子，$Z_t=e^{-itP_z}$ 在此域强连续。对 $w\in\operatorname{Dom}C$，$C[Z_t w]$ 的导数可按
$$
    C[Z_t w]-C[w]=2\Re\langle Cw,(Z_t-1)w\rangle
                             +C[(Z_t-1)w]
$$
在零点用两向导数核对，左侧导数显式等于 $2\|e^zw\|^2$。这证明了弱交换子的相对界可取 $K=2$。不能取更小的 $K$，把固定光滑紧支函数沿 $z$ 送到正无穷即可，算子图逼近允许换成有界谱带测试。

在原两个质量坐标上 $Z_t$ 仅作用于第二个变量，$\xi(a,b)\mapsto e^{-g t}\xi(a,e^{-t}b)$。它保持半径且满足 $\|\mathsf M Z_t\xi\|^2\le e^{2|t|}\|\mathsf M\xi\|^2$。磁点标签 $\gamma=I1$ 是常数分布，所以 $Z_t\gamma=e^{-g t}\gamma$。其比例导数恰为 $-\ell(g/\ell)$。在这个例子中，径向能量 $K_*=\mathsf M^2/4+R^2$ 的磁点谱底为 $h$。事实上在第一变量上，$R^2+a^2/4$ 保持 $e^{-a^2/4}$ 乘 $a^2$ 的次数至多 $n$ 的多项式空间，按次数排序为三角形，对角为 $h+2j$，$0\le j\le n$。这些函数由高斯对参数求导给出，属于共同算子域。它们张成稠密，因与全部配对为零由 Laplace 解析延拓给出与全部高斯配对为零。故第一变量的谱底恰为 $h$，底层高斯与常数配对非零。第二变量的谱从零开始，任意近零段均与常数分布配对非零。因而不能只由这些质量关系推出[正振子的低谱消失](../copy/oscillator.md#结论)。
