# 固定删线环境后的横向自由场

取[随机维数模型](state.md)的原有序点，$N\ge2$，$0\le r<1$ 固定，设 $p=1-r$。给磁化方向 $e$，取条件自旋概率 $Q_r^e$，使用[逐条揭示](filtration.md)的耦合。记原模型的横向牛顿核系数为 $A$，写
$$
   C(f,g)=A\iint\frac{f(x)g(y)}{4\pi|x-y|}\,dx\,dy,\qquad
   \alpha=\frac m{2d},\qquad D=\frac{\rho}{2d},\quad \rho=m^2/A .
$$
用 $[\ ]_L$ 表示[按联合均值中心化的磁窗](energy.md)。以下为研究证明，待复核。

## 定理

在任一包含 $e$ 的正交基中，以 $X$ 表示沿 $e$ 的坐标，以 $Y_j$ 表示其它坐标。再写 $U_{r,L}(f)=[u(R_r)]_L(f)$。对任意固定的实光滑紧支测试 $f_0,\ldots,f_{N-1}$，
$$
 \boxed{\quad
   Q_r^e\exp\left\{\mathrm i\left(
       [X]_L(f_0)+\frac\alpha{\sqrt p}U_{r,L}(f_0)
               +\sum_{j=1}^{N-1}[Y_j]_L(f_j)\right)\right\}
      \ \longrightarrow\
         \exp\left(-\frac12\sum_{j=1}^{N-1}C(f_j,f_j)\right)
                  \quad\text{于环境的 }L^1 .
       \quad}                                                        \tag{1}
$$
等价地，对固定有限组磁窗，给定环境后的横向联合分布依概率趋于 $N-1$ 份独立的无质量高斯自由场的相应分布。其所有混合矩也在环境 $L^1$ 中收敛。纵向若以自己的条件均值中心化，在该尺度趋零。以联合均值中心化时多出一项由环境给定的平移，其随机极限为协方差 $r C$ 的高斯自由场，独立于横向极限。

删去全部无限线的 $r=1$ 另有[投影分布](state.md#定理)，本页没有将 (1) 推至该端点。下面的证明需要严格正的剩余磁化 $m\sqrt p$。

## 一　剩余时钟的增量

对无限路径 $P$ 写 $n_x(P)$ 为点访问数，
$$
     a_{P,L}(f)=L^{-5/2}\sum_x f(x/L)n_x(P).
$$
在原图上有
$$
 \begin{aligned}
   \sum_P a_{P,L}(f)^2
                &\longrightarrow \alpha^{-2} C(f,f)
                                                  &&\text{于 }L^1,\\
   \max_P |a_{P,L}(f)|&\longrightarrow0 &&\text{依概率}.
 \end{aligned}                                                       \tag{2}
$$
这是[给定图的访问公式](../../phase-diagram/occupation.md#一结论)在这里所需的版本。给出包括两分量的做法。先取 $f\ge0$。以 $v$ 遍历无限线上的访问，位置为 $x(v)$，路径为 $P(v)$，$\ell_{P,L}=\sqrt L\, a_{P,L}(f)$，则平方和为
$$
                    L^{-3}\sum_v f(x(v)/L)\,\ell_{P(v),L}.
$$
先将末因子截在常数 $K$，用[访问处的空间平均 (4)](../ordering/cloud.md#一从固定小盒到实际观察窗)，得到 $L^1$ 收敛，极限为 $d$ 乘起点按 $f(x)\,dx$ 积分的双向布朗截断占用期望。未截断的均值由[总访问 (3)](../ordering/infinite.md#独立指数时刻)趋于对应的未截断值
$$
                  \frac{2d}{D}\iint\frac{f(x)f(y)}{4\pi |x-y|}\,dx\,dy
                         =\alpha^{-2} C(f,f).
$$
故超出任意大截断的平方和期望可一致做小。准确地，对 $\ell>2K$ 用 $\ell\le2(\ell-K)_+$ 即可。这也给出最大项趋零，因为 $\ell\le2K$ 时 $a_{P,L}\le 2K/\sqrt L$。一般测试用非负分解和极化。

固定 $r<t<1$，令 $q=(t-r)/p$，$c=\sqrt{1-q}$。有
$$
 \boxed{\quad
     \mathbb E\!\left[
        \exp\{\mathrm i(U_{t,L}(f)-c^2 U_{r,L}(f))\}\mid\mathcal F_r
                      \right]
          \longrightarrow \exp\left(-\frac{p q c^2}{2\alpha^2}C(f,f)\right)
                               \quad\text{于 }L^1 .
       \quad}                                                        \tag{3}
$$
给定完整的微观图和时刻 $r$ 前的时钟资料，尚未选入的每条线独立以概率 $q$ 进入。故左边括号内的线性变量为
$$
       \sum_{P\text{ 未选}}(\mathbf1_{\{P\text{ 进入}\}}-q)\,a_{P,L}(f)
                          +q[n^\infty]_L(f).
$$
末项由[总访问零涨落 (3)](energy.md#二有限和无限两部分分别没有总长度涨落)在二阶均方下趋零。未选路径平方和依概率趋于 (2) 中极限的 $p$ 倍，因为给定图后选择独立，方差至多为最大项平方乘总平方和，后者的乘积依概率趋零。先用条件 Chebyshev 和一取小再积分即可。再用最大项趋零，独立有界标记的条件特征函数按二阶展开得到 (3) 的极限。模至多一给 $L^1$ 收敛，再退回 $\mathcal F_r$ 作条件。由 $r=0$ 开始用 (3)，也给出上面所说的随机平移极限。

## 二　每次投影产生一个独立横轴

按横向读数所用的轴数作归纳，对所有固定 $r<1$ 同时证明。只有纵向时正是[纵向与红图的比例 (4)](energy.md#三红图与纵向自旋的精确比例)。设结论对至多 $b-1$ 根横轴成立，考虑 $b$ 根。仍用上面的 $q,c$，取
$$
         k=\sqrt q\, e+c e_1,\qquad
         e'=c e-\sqrt q\,e_1 ,
$$
其中 $e_1$ 是 $Y_1$ 的单位轴。$e'$ 与其余所读横轴都在 $k^\perp$ 内。由[投影恒等式 (1)](filtration.md#超平面的条件期望)，给定 $\mathcal F_r$，
$$
       \left(c[X]_L(f)-\sqrt q\,[Y_1]_L(f),\ ([Y_j]_L(f_j))_{2\le j\le b}\right)
$$
的分布可以先揭示到时刻 $t$，再用 $Q_t^{e'}$ 的一根纵轴和其余 $b-1$ 根横轴读取。中心化相容，因为 $m\sqrt{1-t}=c m\sqrt p$。

在第一种读法中，用 $-\alpha U_{r,L}(f)/\sqrt p$ 替换 $[X]_L(f)$；在第二种读法中用 $-\alpha U_{t,L}(f)/(c\sqrt p)$ 替换新纵轴。这些替换在特征函数上都只付趋零的 $L^1$ 误差。把第一种读法的已知平移移到另一侧，第二种读法中就只多出
$$
             -\frac\alpha{c\sqrt p}\big(U_{t,L}(f)-c^2 U_{r,L}(f)\big).
$$
给定 $\mathcal F_t$，其余横轴特征函数由归纳假设可在 $L^1$ 中换成确定的高斯极限。于是再退回 $\mathcal F_r$，上式按 (3) 独立给出方差 $q C(f,f)$。取 $f=-f_1/\sqrt q$ 得到多一根横轴的结论。最后按第一步的比例加回任意纵向测试，证毕。

有限维条件弱收敛可从特征函数的 $L^1$ 收敛取得。例如先对光滑紧支的有限维测试作 Fourier 反演，再用环境平均后的紧性。每一根横轴在环境平均后已有[原纯态投影](state.md#定理)的全部矩收敛，故任意固定阶乘积一致可积，截断再去截断即得条件矩的 $L^1$ 结论。对于纵向条件中心化，只需 (4) 的二阶估计并将环境项投影到条件均值上。
